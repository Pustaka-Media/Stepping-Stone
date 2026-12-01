<h1>Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</h1>

<h2>Daftar Bab Buku 73</h2>

<p><strong>Batas Cakupan:</strong> Respons frekuensi: konsep dan cara memperoleh (eksperimen sinusoida); Bode plot (gain dan fasa; kontribusi pole/zero; integrasi); Nyquist/polar plot; kriteria kestabilan Nyquist; gain margin dan phase margin; bandwidth dan hubungan dengan kecepatan respons; efek noise pada gain tinggi; konversi spesifikasi domain waktu ↔ frekuensi; plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: praktik perangkat lunak). TIDAK membahas desain kompensator penuh (milik Buku 76 (Kontrol Mekatronika dan Robotika)), tidak membahas PID secara rinci (milik Buku 74 (Kontrol Mekatronika dan Robotika)), dan tidak membahas analisis sinyal dan Fourier penuh (milik bidang 01 MATEMATIKA)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini; Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan untuk dipakai pada bab berikutnya, "Teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui penerapan konversi spesifikasi domain waktu ↔ frekuensi pada kasus nyata; Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi; Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi; Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan konversi spesifikasi domain waktu ↔ frekuensi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok konversi spesifikasi domain waktu ↔ frekuensi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan konversi spesifikasi domain waktu ↔ frekuensi pada kasus nyata dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: konversi spesifikasi domain waktu ↔ frekuensi dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — konversi spesifikasi domain waktu ↔ frekuensi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada konversi spesifikasi domain waktu ↔ frekuensi bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal konversi spesifikasi domain waktu ↔ frekuensi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi diambil kasus yang memuat konversi spesifikasi domain waktu ↔ frekuensi, lalu konversi spesifikasi domain waktu ↔ frekuensi dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data konversi spesifikasi domain waktu ↔ frekuensi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga konversi spesifikasi domain waktu ↔ frekuensi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, konversi spesifikasi domain waktu ↔ frekuensi meletakkan bekal bagi seluruh rangkaian teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada konversi spesifikasi domain waktu ↔ frekuensi, kekeliruan khas pembaca adalah tertukar antara konversi spesifikasi domain waktu ↔ frekuensi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Pada akhir subbab, pembaca sanggup membedakan konversi spesifikasi domain waktu ↔ frekuensi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konversi spesifikasi domain waktu ↔ frekuensi, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (konversi spesifikasi domain waktu ↔ frekuensi) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konversi spesifikasi domain waktu ↔ frekuensi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi yang memuat konversi spesifikasi domain waktu ↔ frekuensi: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada konversi spesifikasi domain waktu ↔ frekuensi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konversi spesifikasi domain waktu ↔ frekuensi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Penerapan konversi spesifikasi domain waktu ↔ frekuensi pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan konversi spesifikasi domain waktu ↔ frekuensi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada konversi spesifikasi domain waktu ↔ frekuensi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil konversi spesifikasi domain waktu ↔ frekuensi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: konversi spesifikasi domain waktu ↔ frekuensi dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — konversi spesifikasi domain waktu ↔ frekuensi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada konversi spesifikasi domain waktu ↔ frekuensi bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal konversi spesifikasi domain waktu ↔ frekuensi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi diambil kasus yang memuat konversi spesifikasi domain waktu ↔ frekuensi, lalu konversi spesifikasi domain waktu ↔ frekuensi dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data konversi spesifikasi domain waktu ↔ frekuensi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga konversi spesifikasi domain waktu ↔ frekuensi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada konversi spesifikasi domain waktu ↔ frekuensi, kekeliruan khas pembaca adalah tertukar antara konversi spesifikasi domain waktu ↔ frekuensi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konversi spesifikasi domain waktu ↔ frekuensi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konversi spesifikasi domain waktu ↔ frekuensi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — konversi spesifikasi domain waktu ↔ frekuensi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konversi spesifikasi domain waktu ↔ frekuensi diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konversi spesifikasi domain waktu ↔ frekuensi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konversi spesifikasi domain waktu ↔ frekuensi dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada konversi spesifikasi domain waktu ↔ frekuensi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konversi spesifikasi domain waktu ↔ frekuensi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konversi spesifikasi domain waktu ↔ frekuensi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konversi spesifikasi domain waktu ↔ frekuensi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konversi spesifikasi domain waktu ↔ frekuensi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konversi spesifikasi domain waktu ↔ frekuensi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konversi spesifikasi domain waktu ↔ frekuensi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — konversi spesifikasi domain waktu ↔ frekuensi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konversi spesifikasi domain waktu ↔ frekuensi diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konversi spesifikasi domain waktu ↔ frekuensi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konversi spesifikasi domain waktu ↔ frekuensi dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada konversi spesifikasi domain waktu ↔ frekuensi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konversi spesifikasi domain waktu ↔ frekuensi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konversi spesifikasi domain waktu ↔ frekuensi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Sintesis sementara mengenai konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konversi spesifikasi domain waktu ↔ frekuensi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konversi spesifikasi domain waktu ↔ frekuensi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil konversi spesifikasi domain waktu ↔ frekuensi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai konversi spesifikasi domain waktu ↔ frekuensi dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konversi spesifikasi domain waktu ↔ frekuensi, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — konversi spesifikasi domain waktu ↔ frekuensi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konversi spesifikasi domain waktu ↔ frekuensi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi yang memuat konversi spesifikasi domain waktu ↔ frekuensi: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada konversi spesifikasi domain waktu ↔ frekuensi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konversi spesifikasi domain waktu ↔ frekuensi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait konversi spesifikasi domain waktu ↔ frekuensi untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada integrasi)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada konversi spesifikasi domain waktu ↔ frekuensi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Besaran dan hubungan kunci pada integrasi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian integrasi) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar integrasi); Mekanisme integrasi) langkah demi langkah; Bukti, data, dan contoh pendukung integrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada integrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrasi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrasi) dalam besaran dan hubungan kunci pada integrasi)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — integrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi) diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi) dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada integrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada integrasi). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrasi) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada integrasi). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar integrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar integrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada integrasi)</li>
    <li>Pokok hubungan dasar integrasi) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi), dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (integrasi)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada integrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada integrasi) yang memuat integrasi): diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada integrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada integrasi). Ruang subbab sebelumnya ("Pengertian integrasi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme integrasi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian integrasi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme integrasi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme integrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrasi) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrasi) langkah demi langkah dalam besaran dan hubungan kunci pada integrasi)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi) dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — integrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi) bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada integrasi) diambil kasus yang memuat integrasi), lalu integrasi) dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada integrasi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar integrasi)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar integrasi)" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung integrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada integrasi) dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrasi), kekeliruan khas pembaca adalah tertukar antara integrasi) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung integrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrasi) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada integrasi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung integrasi) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi) dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — integrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi) bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada integrasi) diambil kasus yang memuat integrasi), lalu integrasi) dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada integrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme integrasi) langkah demi langkah") dan subbab berikutnya ("Penerapan integrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme integrasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan integrasi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada integrasi) dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan integrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan integrasi) pada kasus nyata dalam besaran dan hubungan kunci pada integrasi)</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi) dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (integrasi)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada integrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi) bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada integrasi) diambil kasus yang memuat integrasi), lalu integrasi) dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada integrasi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung integrasi)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung integrasi)" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model integrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada integrasi) dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrasi), kekeliruan khas pembaca adalah tertukar antara integrasi) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model integrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi). Pada akhir subbab, pembaca sanggup membedakan integrasi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada integrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada integrasi)</li>
    <li>Pokok kegagalan model integrasi) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi) dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — integrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi) bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada integrasi) diambil kasus yang memuat integrasi), lalu integrasi) dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada integrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan integrasi) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan integrasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan integrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada integrasi) dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan integrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrasi) dalam besaran dan hubungan kunci pada integrasi)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (integrasi)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada integrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi) diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi) dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada integrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model integrasi)" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada integrasi) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada integrasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui batas keabsahan dan kegagalan model kriteria kestabilan Nyquist; Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist; Sejarah singkat pemahaman tentang kriteria kestabilan Nyquist; Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria kestabilan Nyquist — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist</li>
    <li>Pokok kegagalan model kriteria kestabilan Nyquist pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kestabilan Nyquist sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kriteria kestabilan Nyquist — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kestabilan Nyquist diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kestabilan Nyquist pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kestabilan Nyquist dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada kriteria kestabilan Nyquist, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kestabilan Nyquist yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kestabilan Nyquist dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kriteria kestabilan Nyquist meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kestabilan Nyquist sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Pada akhir subbab, pembaca sanggup membedakan kriteria kestabilan Nyquist dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kriteria kestabilan Nyquist dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kestabilan Nyquist dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kriteria kestabilan Nyquist — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kestabilan Nyquist bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kestabilan Nyquist dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist diambil kasus yang memuat kriteria kestabilan Nyquist, lalu kriteria kestabilan Nyquist dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kestabilan Nyquist dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kestabilan Nyquist harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kriteria kestabilan Nyquist", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kriteria kestabilan Nyquist, kekeliruan khas pembaca adalah tertukar antara kriteria kestabilan Nyquist dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kestabilan Nyquist tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kriteria kestabilan Nyquist dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kestabilan Nyquist dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kestabilan Nyquist — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kestabilan Nyquist bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kestabilan Nyquist dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist diambil kasus yang memuat kriteria kestabilan Nyquist, lalu kriteria kestabilan Nyquist dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kestabilan Nyquist dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kestabilan Nyquist harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria kestabilan Nyquist dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kestabilan Nyquist, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kestabilan Nyquist — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kestabilan Nyquist.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kestabilan Nyquist, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist yang memuat kriteria kestabilan Nyquist: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada kriteria kestabilan Nyquist baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kestabilan Nyquist diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kestabilan Nyquist, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kriteria kestabilan Nyquist") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kriteria kestabilan Nyquist" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kriteria kestabilan Nyquist", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kriteria kestabilan Nyquist ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria kestabilan Nyquist dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kriteria kestabilan Nyquist dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kestabilan Nyquist dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kestabilan Nyquist — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kestabilan Nyquist bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kestabilan Nyquist dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist diambil kasus yang memuat kriteria kestabilan Nyquist, lalu kriteria kestabilan Nyquist dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kestabilan Nyquist dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kestabilan Nyquist harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kriteria kestabilan Nyquist dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar konversi spesifikasi domain waktu ↔ frekuensi; Bukti, data, dan contoh pendukung konversi spesifikasi domain waktu ↔ frekuensi; Batas keabsahan dan kegagalan model konversi spesifikasi domain waktu ↔ frekuensi; Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konversi spesifikasi domain waktu ↔ frekuensi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Pokok hubungan dasar konversi spesifikasi domain waktu ↔ frekuensi pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konversi spesifikasi domain waktu ↔ frekuensi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (konversi spesifikasi domain waktu ↔ frekuensi) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konversi spesifikasi domain waktu ↔ frekuensi diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konversi spesifikasi domain waktu ↔ frekuensi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konversi spesifikasi domain waktu ↔ frekuensi dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada konversi spesifikasi domain waktu ↔ frekuensi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konversi spesifikasi domain waktu ↔ frekuensi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konversi spesifikasi domain waktu ↔ frekuensi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, konversi spesifikasi domain waktu ↔ frekuensi meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konversi spesifikasi domain waktu ↔ frekuensi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konversi spesifikasi domain waktu ↔ frekuensi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok konversi spesifikasi domain waktu ↔ frekuensi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung konversi spesifikasi domain waktu ↔ frekuensi pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konversi spesifikasi domain waktu ↔ frekuensi, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — konversi spesifikasi domain waktu ↔ frekuensi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konversi spesifikasi domain waktu ↔ frekuensi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi yang memuat konversi spesifikasi domain waktu ↔ frekuensi: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada konversi spesifikasi domain waktu ↔ frekuensi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konversi spesifikasi domain waktu ↔ frekuensi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Batas keabsahan dan kegagalan model konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada konversi spesifikasi domain waktu ↔ frekuensi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Pada akhir subbab, pembaca sanggup membedakan konversi spesifikasi domain waktu ↔ frekuensi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Pokok kegagalan model konversi spesifikasi domain waktu ↔ frekuensi pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: konversi spesifikasi domain waktu ↔ frekuensi dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — konversi spesifikasi domain waktu ↔ frekuensi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada konversi spesifikasi domain waktu ↔ frekuensi bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal konversi spesifikasi domain waktu ↔ frekuensi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi diambil kasus yang memuat konversi spesifikasi domain waktu ↔ frekuensi, lalu konversi spesifikasi domain waktu ↔ frekuensi dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data konversi spesifikasi domain waktu ↔ frekuensi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga konversi spesifikasi domain waktu ↔ frekuensi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada konversi spesifikasi domain waktu ↔ frekuensi, kekeliruan khas pembaca adalah tertukar antara konversi spesifikasi domain waktu ↔ frekuensi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil konversi spesifikasi domain waktu ↔ frekuensi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konversi spesifikasi domain waktu ↔ frekuensi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — konversi spesifikasi domain waktu ↔ frekuensi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konversi spesifikasi domain waktu ↔ frekuensi diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konversi spesifikasi domain waktu ↔ frekuensi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konversi spesifikasi domain waktu ↔ frekuensi dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada konversi spesifikasi domain waktu ↔ frekuensi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konversi spesifikasi domain waktu ↔ frekuensi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konversi spesifikasi domain waktu ↔ frekuensi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konversi spesifikasi domain waktu ↔ frekuensi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konversi spesifikasi domain waktu ↔ frekuensi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok konversi spesifikasi domain waktu ↔ frekuensi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konversi spesifikasi domain waktu ↔ frekuensi, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — konversi spesifikasi domain waktu ↔ frekuensi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konversi spesifikasi domain waktu ↔ frekuensi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi yang memuat konversi spesifikasi domain waktu ↔ frekuensi: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada konversi spesifikasi domain waktu ↔ frekuensi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konversi spesifikasi domain waktu ↔ frekuensi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konversi spesifikasi domain waktu ↔ frekuensi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada konversi spesifikasi domain waktu ↔ frekuensi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konversi spesifikasi domain waktu ↔ frekuensi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konversi spesifikasi domain waktu ↔ frekuensi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (konversi spesifikasi domain waktu ↔ frekuensi) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konversi spesifikasi domain waktu ↔ frekuensi diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konversi spesifikasi domain waktu ↔ frekuensi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konversi spesifikasi domain waktu ↔ frekuensi dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada konversi spesifikasi domain waktu ↔ frekuensi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konversi spesifikasi domain waktu ↔ frekuensi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konversi spesifikasi domain waktu ↔ frekuensi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konversi spesifikasi domain waktu ↔ frekuensi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konversi spesifikasi domain waktu ↔ frekuensi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tunak ditentukan tipe sistem dan bentuk masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konversi spesifikasi domain waktu ↔ frekuensi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Pada akhir subbab, pembaca sanggup membedakan konversi spesifikasi domain waktu ↔ frekuensi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam konversi spesifikasi domain waktu ↔ frekuensi dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konversi spesifikasi domain waktu ↔ frekuensi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (konversi spesifikasi domain waktu ↔ frekuensi) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konversi spesifikasi domain waktu ↔ frekuensi diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konversi spesifikasi domain waktu ↔ frekuensi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konversi spesifikasi domain waktu ↔ frekuensi dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada konversi spesifikasi domain waktu ↔ frekuensi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konversi spesifikasi domain waktu ↔ frekuensi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konversi spesifikasi domain waktu ↔ frekuensi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang konversi spesifikasi domain waktu ↔ frekuensi" sebagai bekal masuk; tanpa bekal itu, konversi spesifikasi domain waktu ↔ frekuensi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi untuk dipakai pada bab berikutnya, "Studi kasus: kontribusi pole/zero pada sistem nyata". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konversi spesifikasi domain waktu ↔ frekuensi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konversi spesifikasi domain waktu ↔ frekuensi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami konversi spesifikasi domain waktu ↔ frekuensi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tunak ditentukan tipe sistem dan bentuk masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Studi kasus: kontribusi pole/zero pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kontribusi pole/zero dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kontribusi pole/zero; Mekanisme kontribusi pole/zero langkah demi langkah; Bukti, data, dan contoh pendukung kontribusi pole/zero. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: kontribusi pole/zero pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kontribusi pole/zero dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontribusi pole/zero secara tepat dalam rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontribusi pole/zero tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kontribusi pole/zero dalam studi kasus: kontribusi pole/zero pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kontribusi pole/zero sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — kontribusi pole/zero — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: kontribusi pole/zero pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kontribusi pole/zero diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kontribusi pole/zero pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kontribusi pole/zero dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada kontribusi pole/zero, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kontribusi pole/zero yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kontribusi pole/zero dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kontribusi pole/zero pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kontribusi pole/zero") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kontribusi pole/zero meletakkan bekal bagi seluruh rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kontribusi pole/zero", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kontribusi pole/zero sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kontribusi pole/zero</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontribusi pole/zero secara tepat dalam rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontribusi pole/zero tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: kontribusi pole/zero pada sistem nyata</li>
    <li>Pokok hubungan dasar kontribusi pole/zero pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kontribusi pole/zero dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (kontribusi pole/zero) diurai lebih dulu, sebab kekeliruan pada studi kasus: kontribusi pole/zero pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kontribusi pole/zero bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kontribusi pole/zero dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: kontribusi pole/zero pada sistem nyata diambil kasus yang memuat kontribusi pole/zero, lalu kontribusi pole/zero dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kontribusi pole/zero dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kontribusi pole/zero harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: kontribusi pole/zero pada sistem nyata. Ruang subbab sebelumnya ("Pengertian kontribusi pole/zero dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme kontribusi pole/zero langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kontribusi pole/zero dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kontribusi pole/zero kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme kontribusi pole/zero langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: kontribusi pole/zero pada sistem nyata dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kontribusi pole/zero, kekeliruan khas pembaca adalah tertukar antara kontribusi pole/zero dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme kontribusi pole/zero langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontribusi pole/zero secara tepat dalam rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kontribusi pole/zero dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kontribusi pole/zero langkah demi langkah dalam studi kasus: kontribusi pole/zero pada sistem nyata</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kontribusi pole/zero, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kontribusi pole/zero) diurai lebih dulu, sebab kekeliruan pada studi kasus: kontribusi pole/zero pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kontribusi pole/zero.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kontribusi pole/zero, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: kontribusi pole/zero pada sistem nyata yang memuat kontribusi pole/zero: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada kontribusi pole/zero baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kontribusi pole/zero diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kontribusi pole/zero, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: kontribusi pole/zero pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kontribusi pole/zero") dan subbab berikutnya ("Bukti, data, dan contoh pendukung kontribusi pole/zero") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kontribusi pole/zero" sebagai bekal masuk; tanpa bekal itu, kontribusi pole/zero kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kontribusi pole/zero", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kontribusi pole/zero ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung kontribusi pole/zero</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontribusi pole/zero secara tepat dalam rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontribusi pole/zero tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: kontribusi pole/zero pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kontribusi pole/zero pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kontribusi pole/zero sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — kontribusi pole/zero — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: kontribusi pole/zero pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kontribusi pole/zero diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kontribusi pole/zero pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kontribusi pole/zero dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada kontribusi pole/zero, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kontribusi pole/zero yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kontribusi pole/zero dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kontribusi pole/zero pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme kontribusi pole/zero langkah demi langkah") dan subbab berikutnya ("Penerapan kontribusi pole/zero pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kontribusi pole/zero langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kontribusi pole/zero kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kontribusi pole/zero pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kontribusi pole/zero sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan kontribusi pole/zero pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontribusi pole/zero secara tepat dalam rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontribusi pole/zero tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kontribusi pole/zero pada kasus nyata dalam studi kasus: kontribusi pole/zero pada sistem nyata</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kontribusi pole/zero, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kontribusi pole/zero) diurai lebih dulu, sebab kekeliruan pada studi kasus: kontribusi pole/zero pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kontribusi pole/zero.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kontribusi pole/zero, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: kontribusi pole/zero pada sistem nyata yang memuat kontribusi pole/zero: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada kontribusi pole/zero baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kontribusi pole/zero diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kontribusi pole/zero, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: kontribusi pole/zero pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kontribusi pole/zero") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kontribusi pole/zero") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kontribusi pole/zero" sebagai bekal masuk; tanpa bekal itu, kontribusi pole/zero kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kontribusi pole/zero", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kontribusi pole/zero ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai kontribusi pole/zero</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontribusi pole/zero secara tepat dalam rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kontribusi pole/zero — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kontribusi pole/zero dalam studi kasus: kontribusi pole/zero pada sistem nyata</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kontribusi pole/zero dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — kontribusi pole/zero — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: kontribusi pole/zero pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kontribusi pole/zero bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kontribusi pole/zero dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: kontribusi pole/zero pada sistem nyata diambil kasus yang memuat kontribusi pole/zero, lalu kontribusi pole/zero dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kontribusi pole/zero dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kontribusi pole/zero harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: kontribusi pole/zero pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan kontribusi pole/zero pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kontribusi pole/zero") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kontribusi pole/zero pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kontribusi pole/zero kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kontribusi pole/zero", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: kontribusi pole/zero pada sistem nyata dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kontribusi pole/zero, kekeliruan khas pembaca adalah tertukar antara kontribusi pole/zero dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan kontribusi pole/zero</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontribusi pole/zero secara tepat dalam rangkaian studi kasus: kontribusi pole/zero pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kontribusi pole/zero — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kontribusi pole/zero dalam studi kasus: kontribusi pole/zero pada sistem nyata</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kontribusi pole/zero sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (kontribusi pole/zero) diurai lebih dulu, sebab kekeliruan pada studi kasus: kontribusi pole/zero pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kontribusi pole/zero diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kontribusi pole/zero pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kontribusi pole/zero dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada kontribusi pole/zero, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kontribusi pole/zero yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kontribusi pole/zero dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kontribusi pole/zero pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kontribusi pole/zero") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kontribusi pole/zero" sebagai bekal masuk; tanpa bekal itu, kontribusi pole/zero kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: kontribusi pole/zero pada sistem nyata untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar gain margin dan phase margin". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kontribusi pole/zero sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kontribusi pole/zero rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: kontribusi pole/zero pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tunak ditentukan tipe sistem dan bentuk masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pertanyaan terbuka seputar gain margin dan phase margin</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian gain margin dan phase margin dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung gain margin dan phase margin; Pertanyaan terbuka terkait gain margin dan phase margin; Teknik pengukuran yang terkait dengan gain margin dan phase margin. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar gain margin dan phase margin sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gain margin dan phase margin dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian pertanyaan terbuka seputar gain margin dan phase margin. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gain margin dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gain margin dalam pertanyaan terbuka seputar gain margin dan phase margin</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gain margin dan phase margin sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — gain margin; phase margin — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar gain margin dan phase margin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gain margin dan phase margin diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gain margin dan phase margin pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gain margin dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada gain margin dan phase margin, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gain margin yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gain margin dan phase margin dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gain margin dan phase margin. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gain margin dan phase margin meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar gain margin dan phase margin. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gain margin dan phase margin sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian pertanyaan terbuka seputar gain margin dan phase margin. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gain margin — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar gain margin dan phase margin</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gain margin pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gain margin dan phase margin, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (gain margin; phase margin) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gain margin dan phase margin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gain margin dan phase margin.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gain margin dan phase margin, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar gain margin dan phase margin yang memuat gain margin: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada gain margin dan phase margin baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gain margin diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gain margin dan phase margin, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar gain margin dan phase margin. Ruang subbab sebelumnya ("Pengertian gain margin dan phase margin dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian gain margin dan phase margin dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian pertanyaan terbuka seputar gain margin dan phase margin. Pada akhir subbab, pembaca sanggup membedakan gain margin dari phase margin dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar gain margin dan phase margin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gain margin dalam pertanyaan terbuka seputar gain margin dan phase margin</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gain margin dan phase margin dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — gain margin; phase margin — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar gain margin dan phase margin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gain margin dan phase margin bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gain margin dan phase margin dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar gain margin dan phase margin diambil kasus yang memuat gain margin, lalu gain margin dan phase margin dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gain margin dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gain margin dan phase margin harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gain margin dan phase margin. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gain margin dan phase margin") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gain margin dan phase margin" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar gain margin dan phase margin dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian pertanyaan terbuka seputar gain margin dan phase margin. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gain margin — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gain margin dalam pertanyaan terbuka seputar gain margin dan phase margin</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gain margin dan phase margin sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (gain margin; phase margin) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gain margin dan phase margin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gain margin dan phase margin diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gain margin dan phase margin pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gain margin dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada gain margin dan phase margin, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gain margin yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gain margin dan phase margin dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gain margin dan phase margin dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gain margin dan phase margin") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gain margin dan phase margin" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gain margin dan phase margin sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gain margin dan phase margin rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar gain margin dan phase margin. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian pertanyaan terbuka seputar gain margin dan phase margin. Pada akhir subbab, pembaca sanggup membedakan gain margin dari phase margin dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar gain margin dan phase margin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gain margin dalam pertanyaan terbuka seputar gain margin dan phase margin</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gain margin dan phase margin, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — gain margin; phase margin — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar gain margin dan phase margin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gain margin dan phase margin.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gain margin dan phase margin, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar gain margin dan phase margin yang memuat gain margin: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada gain margin dan phase margin baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gain margin diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gain margin dan phase margin, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar gain margin dan phase margin. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gain margin dan phase margin" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar gain margin dan phase margin untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang; Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang; Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata; Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Pokok hubungan dasar plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PID menggabungkan koreksi kini, lampau, dan antisipasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") dan subbab berikutnya ("Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Pada akhir subbab, pembaca sanggup membedakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") dan subbab berikutnya ("Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PID menggabungkan koreksi kini, lampau, dan antisipasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diambil kasus yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab sebelumnya ("Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dalam batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang untuk dipakai pada bab berikutnya, "Pendalaman: integrasi)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendalaman: integrasi)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian integrasi) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung integrasi); Penerapan integrasi) pada kasus nyata; Pertanyaan terbuka terkait integrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: integrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrasi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian pendalaman: integrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrasi) dalam pendalaman: integrasi)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — integrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: integrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi) diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada integrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: integrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrasi) meletakkan bekal bagi seluruh rangkaian pendalaman: integrasi). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung integrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung integrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian pendalaman: integrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: integrasi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung integrasi) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi), dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — integrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: integrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: integrasi) yang memuat integrasi): diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada integrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: integrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian integrasi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan integrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian integrasi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan integrasi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan integrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian pendalaman: integrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan integrasi) pada kasus nyata dalam pendalaman: integrasi)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (integrasi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: integrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi) diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi) dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada integrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: integrasi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung integrasi)") dan subbab berikutnya ("Pertanyaan terbuka terkait integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung integrasi)" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait integrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: integrasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait integrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian pendalaman: integrasi). Pada akhir subbab, pembaca sanggup membedakan integrasi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: integrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait integrasi) dalam pendalaman: integrasi)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — integrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: integrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi) diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi) dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada integrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: integrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan integrasi) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan integrasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai integrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai integrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi) secara tepat dalam rangkaian pendalaman: integrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai integrasi) dalam pendalaman: integrasi)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi), dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — integrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: integrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: integrasi) yang memuat integrasi): diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada integrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: integrasi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait integrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait integrasi)" sebagai bekal masuk; tanpa bekal itu, integrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: integrasi) untuk dipakai pada bab berikutnya, "Teknik analisis terkait bode plot (gain dan fasa". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teknik analisis terkait bode plot (gain dan fasa</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini; Mekanisme bode plot (gain dan fasa langkah demi langkah; Bukti, data, dan contoh pendukung bode plot (gain dan fasa; Penerapan bode plot (gain dan fasa pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait bode plot (gain dan fasa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian teknik analisis terkait bode plot (gain dan fasa. Pada akhir subbab, pembaca sanggup membedakan bode plot (gain dari fasa dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait bode plot (gain dan fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bode plot (gain dalam teknik analisis terkait bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot (gain dan fasa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (bode plot (gain; fasa) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait bode plot (gain dan fasa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot (gain dan fasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot (gain dan fasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait bode plot (gain dan fasa yang memuat bode plot (gain: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada bode plot (gain dan fasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot (gain diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot (gain dan fasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait bode plot (gain dan fasa. Ruang subbab berikutnya ("Mekanisme bode plot (gain dan fasa langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot (gain dan fasa meletakkan bekal bagi seluruh rangkaian teknik analisis terkait bode plot (gain dan fasa. Ke depan, hasilnya diteruskan ke "Mekanisme bode plot (gain dan fasa langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme bode plot (gain dan fasa langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian teknik analisis terkait bode plot (gain dan fasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot (gain tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bode plot (gain dalam teknik analisis terkait bode plot (gain dan fasa</li>
    <li>Pokok fasa langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait bode plot (gain dan fasa. Ruang subbab sebelumnya ("Pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait bode plot (gain dan fasa dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian teknik analisis terkait bode plot (gain dan fasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot (gain tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait bode plot (gain dan fasa</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung bode plot (gain pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait bode plot (gain dan fasa. Ruang subbab sebelumnya ("Mekanisme bode plot (gain dan fasa langkah demi langkah") dan subbab berikutnya ("Penerapan bode plot (gain dan fasa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bode plot (gain dan fasa langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan bode plot (gain dan fasa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait bode plot (gain dan fasa dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan bode plot (gain dan fasa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian teknik analisis terkait bode plot (gain dan fasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot (gain tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bode plot (gain dalam teknik analisis terkait bode plot (gain dan fasa</li>
    <li>Pokok fasa pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait bode plot (gain dan fasa. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung bode plot (gain dan fasa") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait bode plot (gain dan fasa dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian teknik analisis terkait bode plot (gain dan fasa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot (gain — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait bode plot (gain dan fasa</li>
    <li>Pokok kegagalan model bode plot (gain pada subbab ini</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot (gain dan fasa sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot (gain dan fasa diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot (gain dan fasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot (gain dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada bode plot (gain dan fasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot (gain yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot (gain dan fasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait bode plot (gain dan fasa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan bode plot (gain dan fasa pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bode plot (gain dan fasa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot (gain dan fasa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian teknik analisis terkait bode plot (gain dan fasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot (gain dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bode plot (gain dalam teknik analisis terkait bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot (gain dan fasa sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot (gain dan fasa diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot (gain dan fasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot (gain dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada bode plot (gain dan fasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot (gain yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot (gain dan fasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait bode plot (gain dan fasa. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bode plot (gain dan fasa") dan subbab berikutnya ("Sintesis sementara mengenai bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot (gain dan fasa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian teknik analisis terkait bode plot (gain dan fasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot (gain dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bode plot (gain dalam teknik analisis terkait bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait bode plot (gain dan fasa. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait bode plot (gain dan fasa untuk dipakai pada bab berikutnya, "Pendalaman: bode plot (gain dan fasa". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait bode plot (gain dan fasa dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendalaman: bode plot (gain dan fasa</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bode plot (gain dan fasa; Penerapan bode plot (gain dan fasa pada kasus nyata; Batas keabsahan dan kegagalan model bode plot (gain dan fasa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: bode plot (gain dan fasa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian pendalaman: bode plot (gain dan fasa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot (gain — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bode plot (gain dalam pendalaman: bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: bode plot (gain dan fasa. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot (gain dan fasa meletakkan bekal bagi seluruh rangkaian pendalaman: bode plot (gain dan fasa. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: bode plot (gain dan fasa dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian pendalaman: bode plot (gain dan fasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot (gain tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: bode plot (gain dan fasa</li>
    <li>Pokok hubungan dasar bode plot (gain pada subbab ini</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot (gain dan fasa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (bode plot (gain; fasa) diurai lebih dulu, sebab kekeliruan pada pendalaman: bode plot (gain dan fasa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot (gain dan fasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot (gain dan fasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: bode plot (gain dan fasa yang memuat bode plot (gain: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada bode plot (gain dan fasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot (gain diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot (gain dan fasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: bode plot (gain dan fasa. Ruang subbab sebelumnya ("Pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan bode plot (gain dan fasa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bode plot (gain dan fasa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan bode plot (gain dan fasa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bode plot (gain dan fasa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan bode plot (gain dan fasa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian pendalaman: bode plot (gain dan fasa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot (gain — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bode plot (gain dalam pendalaman: bode plot (gain dan fasa</li>
    <li>Pokok fasa pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: bode plot (gain dan fasa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bode plot (gain dan fasa") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: bode plot (gain dan fasa dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian pendalaman: bode plot (gain dan fasa. Pada akhir subbab, pembaca sanggup membedakan bode plot (gain dari fasa dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: bode plot (gain dan fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: bode plot (gain dan fasa</li>
    <li>Pokok kegagalan model bode plot (gain pada subbab ini</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot (gain dan fasa sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot (gain dan fasa diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot (gain dan fasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot (gain dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada bode plot (gain dan fasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot (gain yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot (gain dan fasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: bode plot (gain dan fasa. Ruang subbab sebelumnya ("Penerapan bode plot (gain dan fasa pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bode plot (gain dan fasa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot (gain dan fasa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian pendalaman: bode plot (gain dan fasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot (gain dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bode plot (gain dalam pendalaman: bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: bode plot (gain dan fasa. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bode plot (gain dan fasa") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: bode plot (gain dan fasa dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian pendalaman: bode plot (gain dan fasa. Pada akhir subbab, pembaca sanggup membedakan bode plot (gain dari fasa dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: bode plot (gain dan fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bode plot (gain dalam pendalaman: bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: bode plot (gain dan fasa. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: bode plot (gain dan fasa untuk dipakai pada bab berikutnya, "Bukti dan data mengenai kriteria kestabilan Nyquist". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: bode plot (gain dan fasa dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Bukti dan data mengenai kriteria kestabilan Nyquist</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kriteria kestabilan Nyquist dan kedudukannya dalam bab ini; Mekanisme kriteria kestabilan Nyquist langkah demi langkah; Penerapan kriteria kestabilan Nyquist pada kasus nyata; Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai kriteria kestabilan Nyquist sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kriteria kestabilan Nyquist dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian bukti dan data mengenai kriteria kestabilan Nyquist. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kestabilan Nyquist tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kriteria kestabilan Nyquist dalam bukti dan data mengenai kriteria kestabilan Nyquist</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kestabilan Nyquist dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kestabilan Nyquist — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai kriteria kestabilan Nyquist. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kestabilan Nyquist bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kestabilan Nyquist dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai kriteria kestabilan Nyquist diambil kasus yang memuat kriteria kestabilan Nyquist, lalu kriteria kestabilan Nyquist dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kestabilan Nyquist dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kestabilan Nyquist harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kriteria kestabilan Nyquist. Ruang subbab berikutnya ("Mekanisme kriteria kestabilan Nyquist langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kriteria kestabilan Nyquist meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai kriteria kestabilan Nyquist. Ke depan, hasilnya diteruskan ke "Mekanisme kriteria kestabilan Nyquist langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai kriteria kestabilan Nyquist dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kriteria kestabilan Nyquist langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian bukti dan data mengenai kriteria kestabilan Nyquist. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria kestabilan Nyquist dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kriteria kestabilan Nyquist langkah demi langkah dalam bukti dan data mengenai kriteria kestabilan Nyquist</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kestabilan Nyquist, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kestabilan Nyquist) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kriteria kestabilan Nyquist umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kestabilan Nyquist.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kestabilan Nyquist, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kriteria kestabilan Nyquist yang memuat kriteria kestabilan Nyquist: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada kriteria kestabilan Nyquist baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kestabilan Nyquist diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kestabilan Nyquist, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kriteria kestabilan Nyquist. Ruang subbab sebelumnya ("Pengertian kriteria kestabilan Nyquist dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan kriteria kestabilan Nyquist pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kriteria kestabilan Nyquist dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kriteria kestabilan Nyquist pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kriteria kestabilan Nyquist ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kriteria kestabilan Nyquist pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian bukti dan data mengenai kriteria kestabilan Nyquist. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria kestabilan Nyquist — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kriteria kestabilan Nyquist pada kasus nyata dalam bukti dan data mengenai kriteria kestabilan Nyquist</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kestabilan Nyquist dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kestabilan Nyquist) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kriteria kestabilan Nyquist umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kestabilan Nyquist bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kestabilan Nyquist dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai kriteria kestabilan Nyquist diambil kasus yang memuat kriteria kestabilan Nyquist, lalu kriteria kestabilan Nyquist dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kestabilan Nyquist dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kestabilan Nyquist harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kriteria kestabilan Nyquist dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kriteria kestabilan Nyquist langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kriteria kestabilan Nyquist langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai kriteria kestabilan Nyquist dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kriteria kestabilan Nyquist, kekeliruan khas pembaca adalah tertukar antara kriteria kestabilan Nyquist dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian bukti dan data mengenai kriteria kestabilan Nyquist. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria kestabilan Nyquist dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai kriteria kestabilan Nyquist</li>
    <li>Pokok kegagalan model kriteria kestabilan Nyquist pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kestabilan Nyquist sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kestabilan Nyquist) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kriteria kestabilan Nyquist umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kestabilan Nyquist diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kestabilan Nyquist pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kestabilan Nyquist dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada kriteria kestabilan Nyquist, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kestabilan Nyquist yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kestabilan Nyquist dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kriteria kestabilan Nyquist. Ruang subbab sebelumnya ("Penerapan kriteria kestabilan Nyquist pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kriteria kestabilan Nyquist pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kestabilan Nyquist sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian bukti dan data mengenai kriteria kestabilan Nyquist. Pada akhir subbab, pembaca sanggup membedakan kriteria kestabilan Nyquist dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kriteria kestabilan Nyquist.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kriteria kestabilan Nyquist dalam bukti dan data mengenai kriteria kestabilan Nyquist</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kestabilan Nyquist sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kestabilan Nyquist) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kriteria kestabilan Nyquist umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kestabilan Nyquist diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kestabilan Nyquist pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kestabilan Nyquist dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada kriteria kestabilan Nyquist, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kestabilan Nyquist yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kestabilan Nyquist dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kriteria kestabilan Nyquist. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kriteria kestabilan Nyquist" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kestabilan Nyquist sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kriteria kestabilan Nyquist rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai kriteria kestabilan Nyquist. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kestabilan Nyquist secara tepat dalam rangkaian bukti dan data mengenai kriteria kestabilan Nyquist. Pada akhir subbab, pembaca sanggup membedakan kriteria kestabilan Nyquist dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kriteria kestabilan Nyquist.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kriteria kestabilan Nyquist dalam bukti dan data mengenai kriteria kestabilan Nyquist</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kestabilan Nyquist dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kestabilan Nyquist — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai kriteria kestabilan Nyquist. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kestabilan Nyquist bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kestabilan Nyquist dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai kriteria kestabilan Nyquist diambil kasus yang memuat kriteria kestabilan Nyquist, lalu kriteria kestabilan Nyquist dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kestabilan Nyquist dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kestabilan Nyquist harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kriteria kestabilan Nyquist. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kriteria kestabilan Nyquist" sebagai bekal masuk; tanpa bekal itu, kriteria kestabilan Nyquist kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai kriteria kestabilan Nyquist untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang efek noise pada gain tinggi". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai kriteria kestabilan Nyquist dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kriteria kestabilan Nyquist, kekeliruan khas pembaca adalah tertukar antara kriteria kestabilan Nyquist dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sejarah perkembangan pemahaman tentang efek noise pada gain tinggi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian efek noise pada gain tinggi dan kedudukannya dalam bab ini; Penerapan efek noise pada gain tinggi pada kasus nyata; Pertanyaan terbuka terkait efek noise pada gain tinggi; Teknik pengukuran yang terkait dengan efek noise pada gain tinggi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang efek noise pada gain tinggi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian efek noise pada gain tinggi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai efek noise pada gain tinggi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian efek noise pada gain tinggi dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek noise pada gain tinggi dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — efek noise pada gain tinggi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek noise pada gain tinggi bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek noise pada gain tinggi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang efek noise pada gain tinggi diambil kasus yang memuat efek noise pada gain tinggi, lalu efek noise pada gain tinggi dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek noise pada gain tinggi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek noise pada gain tinggi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Ruang subbab berikutnya ("Penerapan efek noise pada gain tinggi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, efek noise pada gain tinggi meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Ke depan, hasilnya diteruskan ke "Penerapan efek noise pada gain tinggi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang efek noise pada gain tinggi dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan efek noise pada gain tinggi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai efek noise pada gain tinggi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan efek noise pada gain tinggi pada kasus nyata dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti efek noise pada gain tinggi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — efek noise pada gain tinggi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur efek noise pada gain tinggi diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi efek noise pada gain tinggi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus efek noise pada gain tinggi dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada efek noise pada gain tinggi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data efek noise pada gain tinggi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang efek noise pada gain tinggi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang efek noise pada gain tinggi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian efek noise pada gain tinggi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian efek noise pada gain tinggi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait efek noise pada gain tinggi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil efek noise pada gain tinggi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada efek noise pada gain tinggi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok efek noise pada gain tinggi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait efek noise pada gain tinggi dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti efek noise pada gain tinggi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (efek noise pada gain tinggi) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang efek noise pada gain tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur efek noise pada gain tinggi diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi efek noise pada gain tinggi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus efek noise pada gain tinggi dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada efek noise pada gain tinggi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data efek noise pada gain tinggi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang efek noise pada gain tinggi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Ruang subbab sebelumnya ("Penerapan efek noise pada gain tinggi pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan efek noise pada gain tinggi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan efek noise pada gain tinggi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil efek noise pada gain tinggi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Pada akhir subbab, pembaca sanggup membedakan efek noise pada gain tinggi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan efek noise pada gain tinggi dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek noise pada gain tinggi dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — efek noise pada gain tinggi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang efek noise pada gain tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek noise pada gain tinggi bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek noise pada gain tinggi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang efek noise pada gain tinggi diambil kasus yang memuat efek noise pada gain tinggi, lalu efek noise pada gain tinggi dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek noise pada gain tinggi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek noise pada gain tinggi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait efek noise pada gain tinggi") dan subbab berikutnya ("Sintesis sementara mengenai efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait efek noise pada gain tinggi" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai efek noise pada gain tinggi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang efek noise pada gain tinggi dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada efek noise pada gain tinggi, kekeliruan khas pembaca adalah tertukar antara efek noise pada gain tinggi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang efek noise pada gain tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai efek noise pada gain tinggi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai efek noise pada gain tinggi dalam sejarah perkembangan pemahaman tentang efek noise pada gain tinggi</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti efek noise pada gain tinggi sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — efek noise pada gain tinggi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang efek noise pada gain tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur efek noise pada gain tinggi diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi efek noise pada gain tinggi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus efek noise pada gain tinggi dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada efek noise pada gain tinggi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data efek noise pada gain tinggi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang efek noise pada gain tinggi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang efek noise pada gain tinggi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan efek noise pada gain tinggi" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang efek noise pada gain tinggi untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil efek noise pada gain tinggi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian bandwidth dan hubungan dengan kecepatan respons dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bandwidth dan hubungan dengan kecepatan respons; Mekanisme bandwidth dan hubungan dengan kecepatan respons langkah demi langkah; Penerapan bandwidth dan hubungan dengan kecepatan respons pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bandwidth dan hubungan dengan kecepatan respons dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bandwidth dan hubungan dengan kecepatan respons secara tepat dalam rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bandwidth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bandwidth dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</li>
    <li>Pokok hubungan dengan kecepatan respons pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bandwidth dan hubungan dengan kecepatan respons dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — bandwidth; hubungan dengan kecepatan respons — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bandwidth dan hubungan dengan kecepatan respons bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bandwidth dan hubungan dengan kecepatan respons dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons diambil kasus yang memuat bandwidth, lalu bandwidth dan hubungan dengan kecepatan respons dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bandwidth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bandwidth dan hubungan dengan kecepatan respons harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bandwidth dan hubungan dengan kecepatan respons") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bandwidth dan hubungan dengan kecepatan respons meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bandwidth dan hubungan dengan kecepatan respons", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bandwidth dan hubungan dengan kecepatan respons</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bandwidth dan hubungan dengan kecepatan respons secara tepat dalam rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bandwidth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</li>
    <li>Pokok hubungan dasar bandwidth pada subbab ini</li>
    <li>Pokok hubungan dengan kecepatan respons pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bandwidth dan hubungan dengan kecepatan respons, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (bandwidth; hubungan dengan kecepatan respons) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bandwidth dan hubungan dengan kecepatan respons.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bandwidth dan hubungan dengan kecepatan respons, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons yang memuat bandwidth: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada bandwidth dan hubungan dengan kecepatan respons baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bandwidth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bandwidth dan hubungan dengan kecepatan respons, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Ruang subbab sebelumnya ("Pengertian bandwidth dan hubungan dengan kecepatan respons dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bandwidth dan hubungan dengan kecepatan respons langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bandwidth dan hubungan dengan kecepatan respons dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bandwidth dan hubungan dengan kecepatan respons kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme bandwidth dan hubungan dengan kecepatan respons langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bandwidth dan hubungan dengan kecepatan respons ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bandwidth dan hubungan dengan kecepatan respons langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bandwidth dan hubungan dengan kecepatan respons secara tepat dalam rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bandwidth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bandwidth dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</li>
    <li>Pokok hubungan dengan kecepatan respons langkah demi langkah pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bandwidth dan hubungan dengan kecepatan respons, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (bandwidth; hubungan dengan kecepatan respons) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bandwidth dan hubungan dengan kecepatan respons.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bandwidth dan hubungan dengan kecepatan respons, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons yang memuat bandwidth: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada bandwidth dan hubungan dengan kecepatan respons baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bandwidth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bandwidth dan hubungan dengan kecepatan respons, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bandwidth dan hubungan dengan kecepatan respons") dan subbab berikutnya ("Penerapan bandwidth dan hubungan dengan kecepatan respons pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bandwidth dan hubungan dengan kecepatan respons" sebagai bekal masuk; tanpa bekal itu, bandwidth dan hubungan dengan kecepatan respons kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan bandwidth dan hubungan dengan kecepatan respons pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bandwidth dan hubungan dengan kecepatan respons ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan bandwidth dan hubungan dengan kecepatan respons pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bandwidth dan hubungan dengan kecepatan respons secara tepat dalam rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bandwidth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bandwidth dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</li>
    <li>Pokok hubungan dengan kecepatan respons pada kasus nyata pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bandwidth dan hubungan dengan kecepatan respons dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (bandwidth; hubungan dengan kecepatan respons) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bandwidth dan hubungan dengan kecepatan respons bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bandwidth dan hubungan dengan kecepatan respons dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons diambil kasus yang memuat bandwidth, lalu bandwidth dan hubungan dengan kecepatan respons dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bandwidth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bandwidth dan hubungan dengan kecepatan respons harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Ruang subbab sebelumnya ("Mekanisme bandwidth dan hubungan dengan kecepatan respons langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bandwidth dan hubungan dengan kecepatan respons") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bandwidth dan hubungan dengan kecepatan respons langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bandwidth dan hubungan dengan kecepatan respons kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bandwidth dan hubungan dengan kecepatan respons", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bandwidth dan hubungan dengan kecepatan respons, kekeliruan khas pembaca adalah tertukar antara bandwidth dan hubungan dengan kecepatan respons, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang bandwidth dan hubungan dengan kecepatan respons</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bandwidth dan hubungan dengan kecepatan respons secara tepat dalam rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bandwidth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bandwidth dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</li>
    <li>Pokok hubungan dengan kecepatan respons pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bandwidth dan hubungan dengan kecepatan respons sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — bandwidth; hubungan dengan kecepatan respons — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bandwidth dan hubungan dengan kecepatan respons diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bandwidth dan hubungan dengan kecepatan respons pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bandwidth dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada bandwidth dan hubungan dengan kecepatan respons, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bandwidth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bandwidth dan hubungan dengan kecepatan respons dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Ruang subbab sebelumnya ("Penerapan bandwidth dan hubungan dengan kecepatan respons pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bandwidth dan hubungan dengan kecepatan respons") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bandwidth dan hubungan dengan kecepatan respons pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bandwidth dan hubungan dengan kecepatan respons kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bandwidth dan hubungan dengan kecepatan respons", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bandwidth dan hubungan dengan kecepatan respons sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bandwidth dan hubungan dengan kecepatan respons</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bandwidth dan hubungan dengan kecepatan respons secara tepat dalam rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bandwidth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bandwidth dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</li>
    <li>Pokok hubungan dengan kecepatan respons pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bandwidth dan hubungan dengan kecepatan respons sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (bandwidth; hubungan dengan kecepatan respons) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bandwidth dan hubungan dengan kecepatan respons diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bandwidth dan hubungan dengan kecepatan respons pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bandwidth dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada bandwidth dan hubungan dengan kecepatan respons, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bandwidth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bandwidth dan hubungan dengan kecepatan respons dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bandwidth dan hubungan dengan kecepatan respons") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bandwidth dan hubungan dengan kecepatan respons") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bandwidth dan hubungan dengan kecepatan respons" sebagai bekal masuk; tanpa bekal itu, bandwidth dan hubungan dengan kecepatan respons kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bandwidth dan hubungan dengan kecepatan respons", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bandwidth dan hubungan dengan kecepatan respons sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bandwidth dan hubungan dengan kecepatan respons rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam bandwidth dan hubungan dengan kecepatan respons</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bandwidth dan hubungan dengan kecepatan respons secara tepat dalam rangkaian batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Pada akhir subbab, pembaca sanggup membedakan bandwidth dari hubungan dengan kecepatan respons dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bandwidth dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons</li>
    <li>Pokok hubungan dengan kecepatan respons pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bandwidth dan hubungan dengan kecepatan respons, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bandwidth; hubungan dengan kecepatan respons — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bandwidth dan hubungan dengan kecepatan respons.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bandwidth dan hubungan dengan kecepatan respons, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons yang memuat bandwidth: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada bandwidth dan hubungan dengan kecepatan respons baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bandwidth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bandwidth dan hubungan dengan kecepatan respons, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan bandwidth dan hubungan dengan kecepatan respons") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan bandwidth dan hubungan dengan kecepatan respons" sebagai bekal masuk; tanpa bekal itu, bandwidth dan hubungan dengan kecepatan respons kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang bandwidth dan hubungan dengan kecepatan respons untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada bode plot (gain dan fasa". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran dan hubungan kunci pada bode plot (gain dan fasa</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar bode plot (gain dan fasa; Penerapan bode plot (gain dan fasa pada kasus nyata; Salah tafsir yang lazim mengenai bode plot (gain dan fasa; Sejarah singkat pemahaman tentang bode plot (gain dan fasa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada bode plot (gain dan fasa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Pada akhir subbab, pembaca sanggup membedakan bode plot (gain dari fasa dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada bode plot (gain dan fasa</li>
    <li>Pokok hubungan dasar bode plot (gain pada subbab ini</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada bode plot (gain dan fasa dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan bode plot (gain dan fasa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot (gain dan fasa meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Ke depan, hasilnya diteruskan ke "Penerapan bode plot (gain dan fasa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada bode plot (gain dan fasa dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan bode plot (gain dan fasa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Pada akhir subbab, pembaca sanggup membedakan bode plot (gain dari fasa dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bode plot (gain dalam besaran dan hubungan kunci pada bode plot (gain dan fasa</li>
    <li>Pokok fasa pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot (gain dan fasa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot (gain dan fasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot (gain dan fasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada bode plot (gain dan fasa yang memuat bode plot (gain: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada bode plot (gain dan fasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot (gain diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot (gain dan fasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada bode plot (gain dan fasa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bode plot (gain dan fasa") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bode plot (gain dan fasa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Pada akhir subbab, pembaca sanggup membedakan bode plot (gain dari fasa dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bode plot (gain dalam besaran dan hubungan kunci pada bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa. Ruang subbab sebelumnya ("Penerapan bode plot (gain dan fasa pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bode plot (gain dan fasa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada bode plot (gain dan fasa dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot (gain dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bode plot (gain dalam besaran dan hubungan kunci pada bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot (gain dan fasa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — bode plot (gain; fasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada bode plot (gain dan fasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot (gain dan fasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot (gain dan fasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada bode plot (gain dan fasa yang memuat bode plot (gain: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada bode plot (gain dan fasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot (gain diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot (gain dan fasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bode plot (gain dan fasa") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot (gain tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bode plot (gain dalam besaran dan hubungan kunci pada bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bode plot (gain dan fasa") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada bode plot (gain dan fasa dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot (gain dan fasa, kekeliruan khas pembaca adalah tertukar antara bode plot (gain dan fasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot (gain tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bode plot (gain dalam besaran dan hubungan kunci pada bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (bode plot (gain; fasa) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada bode plot (gain dan fasa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada bode plot (gain dan fasa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan bode plot (gain dan fasa") dan subbab berikutnya ("Sintesis sementara mengenai bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bode plot (gain dan fasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada bode plot (gain dan fasa dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai bode plot (gain dan fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot (gain dan fasa secara tepat dalam rangkaian besaran dan hubungan kunci pada bode plot (gain dan fasa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot (gain — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bode plot (gain dalam besaran dan hubungan kunci pada bode plot (gain dan fasa</li>
    <li>Pokok fasa pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot (gain dan fasa dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — bode plot (gain; fasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot (gain dan fasa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot (gain dan fasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada bode plot (gain dan fasa diambil kasus yang memuat bode plot (gain, lalu bode plot (gain dan fasa dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot (gain dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot (gain dan fasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bode plot (gain dan fasa. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam bode plot (gain dan fasa" sebagai bekal masuk; tanpa bekal itu, bode plot (gain dan fasa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada bode plot (gain dan fasa untuk dipakai pada bab berikutnya, "Model teoretis untuk efek noise pada gain tinggi". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada bode plot (gain dan fasa dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk efek noise pada gain tinggi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar efek noise pada gain tinggi; Salah tafsir yang lazim mengenai efek noise pada gain tinggi; Pertanyaan terbuka terkait efek noise pada gain tinggi; Sejarah singkat pemahaman tentang efek noise pada gain tinggi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk efek noise pada gain tinggi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian model teoretis untuk efek noise pada gain tinggi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek noise pada gain tinggi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk efek noise pada gain tinggi</li>
    <li>Pokok hubungan dasar efek noise pada gain tinggi pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek noise pada gain tinggi dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — efek noise pada gain tinggi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk efek noise pada gain tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek noise pada gain tinggi bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek noise pada gain tinggi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk efek noise pada gain tinggi diambil kasus yang memuat efek noise pada gain tinggi, lalu efek noise pada gain tinggi dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek noise pada gain tinggi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek noise pada gain tinggi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk efek noise pada gain tinggi. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, efek noise pada gain tinggi meletakkan bekal bagi seluruh rangkaian model teoretis untuk efek noise pada gain tinggi. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai efek noise pada gain tinggi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk efek noise pada gain tinggi dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada efek noise pada gain tinggi, kekeliruan khas pembaca adalah tertukar antara efek noise pada gain tinggi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian model teoretis untuk efek noise pada gain tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai efek noise pada gain tinggi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai efek noise pada gain tinggi dalam model teoretis untuk efek noise pada gain tinggi</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah efek noise pada gain tinggi, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — efek noise pada gain tinggi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk efek noise pada gain tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks efek noise pada gain tinggi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada efek noise pada gain tinggi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk efek noise pada gain tinggi yang memuat efek noise pada gain tinggi: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada efek noise pada gain tinggi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada efek noise pada gain tinggi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada efek noise pada gain tinggi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk efek noise pada gain tinggi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar efek noise pada gain tinggi") dan subbab berikutnya ("Pertanyaan terbuka terkait efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar efek noise pada gain tinggi" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait efek noise pada gain tinggi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada efek noise pada gain tinggi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian model teoretis untuk efek noise pada gain tinggi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok efek noise pada gain tinggi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait efek noise pada gain tinggi dalam model teoretis untuk efek noise pada gain tinggi</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek noise pada gain tinggi dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — efek noise pada gain tinggi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk efek noise pada gain tinggi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek noise pada gain tinggi bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek noise pada gain tinggi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk efek noise pada gain tinggi diambil kasus yang memuat efek noise pada gain tinggi, lalu efek noise pada gain tinggi dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek noise pada gain tinggi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek noise pada gain tinggi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk efek noise pada gain tinggi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai efek noise pada gain tinggi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai efek noise pada gain tinggi" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang efek noise pada gain tinggi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk efek noise pada gain tinggi dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian model teoretis untuk efek noise pada gain tinggi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok efek noise pada gain tinggi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang efek noise pada gain tinggi dalam model teoretis untuk efek noise pada gain tinggi</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah efek noise pada gain tinggi, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (efek noise pada gain tinggi) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk efek noise pada gain tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks efek noise pada gain tinggi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada efek noise pada gain tinggi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk efek noise pada gain tinggi yang memuat efek noise pada gain tinggi: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada efek noise pada gain tinggi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada efek noise pada gain tinggi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada efek noise pada gain tinggi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk efek noise pada gain tinggi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait efek noise pada gain tinggi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait efek noise pada gain tinggi" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam efek noise pada gain tinggi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam efek noise pada gain tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek noise pada gain tinggi secara tepat dalam rangkaian model teoretis untuk efek noise pada gain tinggi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok efek noise pada gain tinggi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam efek noise pada gain tinggi dalam model teoretis untuk efek noise pada gain tinggi</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek noise pada gain tinggi dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — efek noise pada gain tinggi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk efek noise pada gain tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek noise pada gain tinggi bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek noise pada gain tinggi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk efek noise pada gain tinggi diambil kasus yang memuat efek noise pada gain tinggi, lalu efek noise pada gain tinggi dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek noise pada gain tinggi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek noise pada gain tinggi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk efek noise pada gain tinggi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang efek noise pada gain tinggi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang efek noise pada gain tinggi" sebagai bekal masuk; tanpa bekal itu, efek noise pada gain tinggi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk efek noise pada gain tinggi untuk dipakai pada bab berikutnya, "Mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk efek noise pada gain tinggi dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dan kedudukannya dalam bab ini; Mekanisme plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang langkah demi langkah; Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang; Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab berikutnya ("Mekanisme plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang meletakkan bekal bagi seluruh rangkaian mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ke depan, hasilnya diteruskan ke "Mekanisme plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang langkah demi langkah dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab sebelumnya ("Pengertian plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab sebelumnya ("Mekanisme plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang langkah demi langkah") dan subbab berikutnya ("Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Pada akhir subbab, pembaca sanggup membedakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") dan subbab berikutnya ("Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Pada akhir subbab, pembaca sanggup membedakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab sebelumnya ("Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang secara tepat dalam rangkaian mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang yang memuat plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang" sebagai bekal masuk; tanpa bekal itu, plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang untuk dipakai pada bab berikutnya, "Keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada plotting dengan alat bantu (MATLAB/Python) (di luar 12 bidang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme gain margin dan phase margin langkah demi langkah; Bukti, data, dan contoh pendukung gain margin dan phase margin; Pertanyaan terbuka terkait gain margin dan phase margin; Teknik pengukuran yang terkait dengan gain margin dan phase margin. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme gain margin dan phase margin langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gain margin tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gain margin dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini</li>
    <li>Pokok phase margin langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gain margin dan phase margin sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (gain margin; phase margin) diurai lebih dulu, sebab kekeliruan pada keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gain margin dan phase margin diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gain margin dan phase margin pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gain margin dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada gain margin dan phase margin, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gain margin yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gain margin dan phase margin dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gain margin dan phase margin meletakkan bekal bagi seluruh rangkaian keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gain margin dan phase margin sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gain margin dan phase margin rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gain margin tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gain margin pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gain margin dan phase margin, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — gain margin; phase margin — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gain margin dan phase margin.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gain margin dan phase margin, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini yang memuat gain margin: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada gain margin dan phase margin baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gain margin diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gain margin dan phase margin, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme gain margin dan phase margin langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme gain margin dan phase margin langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan gain margin dari phase margin dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gain margin dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gain margin dan phase margin sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (gain margin; phase margin) diurai lebih dulu, sebab kekeliruan pada keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gain margin dan phase margin diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gain margin dan phase margin pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gain margin dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada gain margin dan phase margin, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gain margin yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gain margin dan phase margin dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gain margin dan phase margin") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gain margin dan phase margin" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gain margin dan phase margin sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gain margin tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gain margin dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gain margin dan phase margin dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (gain margin; phase margin) diurai lebih dulu, sebab kekeliruan pada keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gain margin dan phase margin bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gain margin dan phase margin dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini diambil kasus yang memuat gain margin, lalu gain margin dan phase margin dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gain margin dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gain margin dan phase margin harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gain margin dan phase margin") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gain margin dan phase margin" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gain margin dan phase margin, kekeliruan khas pembaca adalah tertukar antara gain margin dan phase margin, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan gain margin dari phase margin dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gain margin dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gain margin dan phase margin, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — gain margin; phase margin — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gain margin dan phase margin.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gain margin dan phase margin, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini yang memuat gain margin: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada gain margin dan phase margin baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gain margin diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gain margin dan phase margin, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gain margin dan phase margin") dan subbab berikutnya ("Sintesis sementara mengenai gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gain margin dan phase margin" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai gain margin dan phase margin", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gain margin dan phase margin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gain margin dan phase margin secara tepat dalam rangkaian keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gain margin tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gain margin dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini</li>
    <li>Pokok phase margin pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gain margin dan phase margin sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — gain margin; phase margin — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gain margin dan phase margin diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gain margin dan phase margin pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gain margin dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada gain margin dan phase margin, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gain margin yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gain margin dan phase margin dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam gain margin dan phase margin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam gain margin dan phase margin" sebagai bekal masuk; tanpa bekal itu, gain margin dan phase margin kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan gain margin dan phase margin dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gain margin dan phase margin sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Teori Sistem Kendali. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
