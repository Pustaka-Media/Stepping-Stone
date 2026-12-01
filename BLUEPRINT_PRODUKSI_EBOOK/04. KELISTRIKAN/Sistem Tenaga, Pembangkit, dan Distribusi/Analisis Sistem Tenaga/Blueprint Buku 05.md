<h1>Stabilitas Sistem Tenaga: Transient Stability</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Swing equation; equal-area criterion; transient stability assessment; critical clearing angle; time domain simulation. TIDAK membahas small signal stability (di rumpun Stabilitas dan Keandalan Sistem Tenaga (Sistem Tenaga, Pembangkit, dan Distribusi))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: stabilitas Sistem Tenaga: Transient Stability untuk dipakai pada bab berikutnya, "Time domain simulation". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Time domain simulation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian time domain simulation dan kedudukannya dalam bab ini; Mekanisme time domain simulation langkah demi langkah; Bukti, data, dan contoh pendukung time domain simulation; Penerapan time domain simulation pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan time domain simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian time domain simulation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian time domain simulation dalam time domain simulation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam time domain simulation. Ruang subbab berikutnya ("Mekanisme time domain simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, time domain simulation meletakkan bekal bagi seluruh rangkaian time domain simulation. Ke depan, hasilnya diteruskan ke "Mekanisme time domain simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme time domain simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme time domain simulation langkah demi langkah dalam time domain simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian time domain simulation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian time domain simulation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada time domain simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam time domain simulation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung time domain simulation pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam time domain simulation. Ruang subbab sebelumnya ("Mekanisme time domain simulation langkah demi langkah") dan subbab berikutnya ("Penerapan time domain simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme time domain simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan time domain simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan time domain simulation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan time domain simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan time domain simulation pada kasus nyata dalam time domain simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam time domain simulation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung time domain simulation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan time domain simulation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai time domain simulation dalam time domain simulation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan time domain simulation pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan time domain simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada time domain simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait time domain simulation dalam time domain simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam time domain simulation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai time domain simulation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang time domain simulation dalam time domain simulation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal time domain simulation untuk dipakai pada bab berikutnya, "Mekanisme di balik swing equation". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik swing equation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme swing equation langkah demi langkah; Batas keabsahan dan kegagalan model swing equation; Salah tafsir yang lazim mengenai swing equation; Pertanyaan terbuka terkait swing equation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik swing equation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme swing equation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian mekanisme di balik swing equation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok swing equation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme swing equation langkah demi langkah dalam mekanisme di balik swing equation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti swing equation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur swing equation diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi swing equation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus swing equation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada swing equation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data swing equation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang swing equation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik swing equation. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, swing equation meletakkan bekal bagi seluruh rangkaian mekanisme di balik swing equation. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil swing equation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada swing equation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik swing equation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian mekanisme di balik swing equation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil swing equation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik swing equation</li>
    <li>Pokok kegagalan model swing equation pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah swing equation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks swing equation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada swing equation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik swing equation yang memuat swing equation: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada swing equation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada swing equation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada swing equation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme swing equation langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme swing equation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian mekanisme di balik swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai swing equation dalam mekanisme di balik swing equation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik swing equation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model swing equation") dan subbab berikutnya ("Pertanyaan terbuka terkait swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik swing equation dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada swing equation, kekeliruan khas pembaca adalah tertukar antara swing equation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian mekanisme di balik swing equation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai swing equation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait swing equation dalam mekanisme di balik swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti swing equation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur swing equation diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi swing equation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus swing equation dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada swing equation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data swing equation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang swing equation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai swing equation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil swing equation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian mekanisme di balik swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang swing equation dalam mekanisme di balik swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait swing equation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik swing equation dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian mekanisme di balik swing equation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok swing equation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan swing equation dalam mekanisme di balik swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik swing equation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang swing equation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik swing equation dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada swing equation, kekeliruan khas pembaca adalah tertukar antara swing equation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian mekanisme di balik swing equation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok swing equation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam swing equation dalam mekanisme di balik swing equation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti swing equation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur swing equation diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi swing equation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus swing equation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada swing equation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data swing equation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang swing equation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik swing equation untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang transient stability assessment". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil swing equation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Salah tafsir yang lazim tentang transient stability assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar transient stability assessment; Bukti, data, dan contoh pendukung transient stability assessment; Penerapan transient stability assessment pada kasus nyata; Batas keabsahan dan kegagalan model transient stability assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang transient stability assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian salah tafsir yang lazim tentang transient stability assessment. Pada akhir subbab, pembaca sanggup membedakan transient stability assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang transient stability assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang transient stability assessment</li>
    <li>Pokok hubungan dasar transient stability assessment pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang transient stability assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, transient stability assessment meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang transient stability assessment. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang transient stability assessment dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada transient stability assessment, kekeliruan khas pembaca adalah tertukar antara transient stability assessment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian salah tafsir yang lazim tentang transient stability assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok transient stability assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang transient stability assessment</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung transient stability assessment pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — transient stability assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang transient stability assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang transient stability assessment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar transient stability assessment") dan subbab berikutnya ("Penerapan transient stability assessment pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan transient stability assessment pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang transient stability assessment dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan transient stability assessment pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian salah tafsir yang lazim tentang transient stability assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai transient stability assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan transient stability assessment pada kasus nyata dalam salah tafsir yang lazim tentang transient stability assessment</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah transient stability assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — transient stability assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang transient stability assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks transient stability assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada transient stability assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang transient stability assessment yang memuat transient stability assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada transient stability assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada transient stability assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada transient stability assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang transient stability assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung transient stability assessment") dan subbab berikutnya ("Batas keabsahan dan kegagalan model transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada transient stability assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian salah tafsir yang lazim tentang transient stability assessment. Pada akhir subbab, pembaca sanggup membedakan transient stability assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang transient stability assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang transient stability assessment</li>
    <li>Pokok kegagalan model transient stability assessment pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah transient stability assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks transient stability assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada transient stability assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang transient stability assessment yang memuat transient stability assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada transient stability assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada transient stability assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada transient stability assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang transient stability assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan transient stability assessment pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan transient stability assessment pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian salah tafsir yang lazim tentang transient stability assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok transient stability assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai transient stability assessment dalam salah tafsir yang lazim tentang transient stability assessment</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang transient stability assessment. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model transient stability assessment") dan subbab berikutnya ("Pertanyaan terbuka terkait transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang transient stability assessment dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada transient stability assessment, kekeliruan khas pembaca adalah tertukar antara transient stability assessment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian salah tafsir yang lazim tentang transient stability assessment. Pada akhir subbab, pembaca sanggup membedakan transient stability assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang transient stability assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait transient stability assessment dalam salah tafsir yang lazim tentang transient stability assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah transient stability assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — transient stability assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang transient stability assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks transient stability assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada transient stability assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang transient stability assessment yang memuat transient stability assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada transient stability assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada transient stability assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada transient stability assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang transient stability assessment. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai transient stability assessment") dan subbab berikutnya ("Sejarah singkat pemahaman tentang transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian salah tafsir yang lazim tentang transient stability assessment. Pada akhir subbab, pembaca sanggup membedakan transient stability assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang transient stability assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang transient stability assessment dalam salah tafsir yang lazim tentang transient stability assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti transient stability assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — transient stability assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang transient stability assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur transient stability assessment diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi transient stability assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus transient stability assessment dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada transient stability assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data transient stability assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang transient stability assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang transient stability assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang transient stability assessment untuk dipakai pada bab berikutnya, "Teknik analisis terkait time domain simulation". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil transient stability assessment sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait time domain simulation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar time domain simulation; Bukti, data, dan contoh pendukung time domain simulation; Penerapan time domain simulation pada kasus nyata; Batas keabsahan dan kegagalan model time domain simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait time domain simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian teknik analisis terkait time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait time domain simulation</li>
    <li>Pokok hubungan dasar time domain simulation pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, time domain simulation meletakkan bekal bagi seluruh rangkaian teknik analisis terkait time domain simulation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada time domain simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian teknik analisis terkait time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait time domain simulation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung time domain simulation pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait time domain simulation. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar time domain simulation") dan subbab berikutnya ("Penerapan time domain simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan time domain simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan time domain simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian teknik analisis terkait time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan time domain simulation pada kasus nyata dalam teknik analisis terkait time domain simulation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung time domain simulation") dan subbab berikutnya ("Batas keabsahan dan kegagalan model time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait time domain simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian teknik analisis terkait time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait time domain simulation</li>
    <li>Pokok kegagalan model time domain simulation pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan time domain simulation pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan time domain simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait time domain simulation dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian teknik analisis terkait time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai time domain simulation dalam teknik analisis terkait time domain simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model time domain simulation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada time domain simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait time domain simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian teknik analisis terkait time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang time domain simulation dalam teknik analisis terkait time domain simulation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait time domain simulation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait time domain simulation untuk dipakai pada bab berikutnya, "Teknik analisis terkait critical clearing angle". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknik analisis terkait critical clearing angle</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui bukti, data, dan contoh pendukung critical clearing angle; Salah tafsir yang lazim mengenai critical clearing angle; Pertanyaan terbuka terkait critical clearing angle; Teknik pengukuran yang terkait dengan critical clearing angle. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait critical clearing angle sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung critical clearing angle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian teknik analisis terkait critical clearing angle. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil critical clearing angle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait critical clearing angle</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung critical clearing angle pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: critical clearing angle dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — critical clearing angle — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait critical clearing angle, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada critical clearing angle bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal critical clearing angle dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait critical clearing angle diambil kasus yang memuat critical clearing angle, lalu critical clearing angle dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data critical clearing angle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga critical clearing angle harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait critical clearing angle dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, critical clearing angle meletakkan bekal bagi seluruh rangkaian teknik analisis terkait critical clearing angle. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai critical clearing angle", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait critical clearing angle dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai critical clearing angle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian teknik analisis terkait critical clearing angle. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil critical clearing angle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai critical clearing angle dalam teknik analisis terkait critical clearing angle</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah critical clearing angle, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — critical clearing angle — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait critical clearing angle. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks critical clearing angle.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada critical clearing angle, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait critical clearing angle yang memuat critical clearing angle: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada critical clearing angle baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada critical clearing angle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada critical clearing angle, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait critical clearing angle dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung critical clearing angle") dan subbab berikutnya ("Pertanyaan terbuka terkait critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung critical clearing angle" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait critical clearing angle", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada critical clearing angle ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait critical clearing angle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian teknik analisis terkait critical clearing angle. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil critical clearing angle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait critical clearing angle dalam teknik analisis terkait critical clearing angle</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah critical clearing angle, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (critical clearing angle) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait critical clearing angle umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks critical clearing angle.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada critical clearing angle, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait critical clearing angle yang memuat critical clearing angle: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada critical clearing angle baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada critical clearing angle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada critical clearing angle, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait critical clearing angle dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai critical clearing angle") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai critical clearing angle" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan critical clearing angle", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan critical clearing angle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian teknik analisis terkait critical clearing angle. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai critical clearing angle — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan critical clearing angle dalam teknik analisis terkait critical clearing angle</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti critical clearing angle sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (critical clearing angle) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait critical clearing angle umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur critical clearing angle diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi critical clearing angle pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus critical clearing angle dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada critical clearing angle, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data critical clearing angle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang critical clearing angle dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait critical clearing angle. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait critical clearing angle") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait critical clearing angle" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam critical clearing angle", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil critical clearing angle sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada critical clearing angle rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait critical clearing angle. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam critical clearing angle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian teknik analisis terkait critical clearing angle. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok critical clearing angle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam critical clearing angle dalam teknik analisis terkait critical clearing angle</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti critical clearing angle sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (critical clearing angle) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait critical clearing angle umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur critical clearing angle diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi critical clearing angle pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus critical clearing angle dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada critical clearing angle, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data critical clearing angle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang critical clearing angle dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait critical clearing angle dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan critical clearing angle" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait critical clearing angle untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang time domain simulation". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil critical clearing angle sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sejarah perkembangan pemahaman tentang time domain simulation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar time domain simulation; Mekanisme time domain simulation langkah demi langkah; Bukti, data, dan contoh pendukung time domain simulation; Penerapan time domain simulation pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang time domain simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang time domain simulation</li>
    <li>Pokok hubungan dasar time domain simulation pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang time domain simulation. Ruang subbab berikutnya ("Mekanisme time domain simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, time domain simulation meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Ke depan, hasilnya diteruskan ke "Mekanisme time domain simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang time domain simulation dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme time domain simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme time domain simulation langkah demi langkah dalam sejarah perkembangan pemahaman tentang time domain simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar time domain simulation") dan subbab berikutnya ("Bukti, data, dan contoh pendukung time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang time domain simulation dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang time domain simulation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung time domain simulation pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme time domain simulation langkah demi langkah") dan subbab berikutnya ("Penerapan time domain simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme time domain simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan time domain simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan time domain simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan time domain simulation pada kasus nyata dalam sejarah perkembangan pemahaman tentang time domain simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung time domain simulation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada time domain simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang time domain simulation dalam sejarah perkembangan pemahaman tentang time domain simulation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan time domain simulation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan time domain simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan time domain simulation dalam sejarah perkembangan pemahaman tentang time domain simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang time domain simulation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang time domain simulation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang time domain simulation dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam time domain simulation dalam sejarah perkembangan pemahaman tentang time domain simulation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang time domain simulation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang time domain simulation untuk dipakai pada bab berikutnya, "Equal-area criterion". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang time domain simulation dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Equal-area criterion</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar equal-area criterion; Penerapan equal-area criterion pada kasus nyata; Salah tafsir yang lazim mengenai equal-area criterion; Sejarah singkat pemahaman tentang equal-area criterion. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan equal-area criterion sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam equal-area criterion</li>
    <li>Pokok hubungan dasar equal-area criterion pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam equal-area criterion. Ruang subbab berikutnya ("Penerapan equal-area criterion pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, equal-area criterion meletakkan bekal bagi seluruh rangkaian equal-area criterion. Ke depan, hasilnya diteruskan ke "Penerapan equal-area criterion pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan equal-area criterion dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada equal-area criterion, kekeliruan khas pembaca adalah tertukar antara equal-area criterion dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan equal-area criterion pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan equal-area criterion pada kasus nyata dalam equal-area criterion</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini equal-area criterion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar equal-area criterion") dan subbab berikutnya ("Salah tafsir yang lazim mengenai equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan equal-area criterion dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada equal-area criterion, kekeliruan khas pembaca adalah tertukar antara equal-area criterion dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian equal-area criterion. Pada akhir subbab, pembaca sanggup membedakan equal-area criterion dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam equal-area criterion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai equal-area criterion dalam equal-area criterion</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam equal-area criterion. Ruang subbab sebelumnya ("Penerapan equal-area criterion pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan equal-area criterion pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada equal-area criterion rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam equal-area criterion. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ETAP mensimulasikan aliran beban dan hubung singkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang equal-area criterion dalam equal-area criterion</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (equal-area criterion) diurai lebih dulu, sebab kekeliruan pada equal-area criterion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam equal-area criterion. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai equal-area criterion") dan subbab berikutnya ("Sintesis sementara mengenai equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai equal-area criterion dalam equal-area criterion</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah equal-area criterion, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks equal-area criterion.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada equal-area criterion, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang equal-area criterion yang memuat equal-area criterion: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada equal-area criterion baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada equal-area criterion diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada equal-area criterion, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam equal-area criterion. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal equal-area criterion untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada transient stability assessment". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Besaran dan hubungan kunci pada transient stability assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar transient stability assessment; Mekanisme transient stability assessment langkah demi langkah; Bukti, data, dan contoh pendukung transient stability assessment; Penerapan transient stability assessment pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada transient stability assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian besaran dan hubungan kunci pada transient stability assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil transient stability assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada transient stability assessment</li>
    <li>Pokok hubungan dasar transient stability assessment pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada transient stability assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme transient stability assessment langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, transient stability assessment meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada transient stability assessment. Ke depan, hasilnya diteruskan ke "Mekanisme transient stability assessment langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada transient stability assessment dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada transient stability assessment, kekeliruan khas pembaca adalah tertukar antara transient stability assessment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme transient stability assessment langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian besaran dan hubungan kunci pada transient stability assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil transient stability assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme transient stability assessment langkah demi langkah dalam besaran dan hubungan kunci pada transient stability assessment</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah transient stability assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (transient stability assessment) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada transient stability assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks transient stability assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada transient stability assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada transient stability assessment yang memuat transient stability assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada transient stability assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada transient stability assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada transient stability assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada transient stability assessment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar transient stability assessment") dan subbab berikutnya ("Bukti, data, dan contoh pendukung transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada transient stability assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian besaran dan hubungan kunci pada transient stability assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok transient stability assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada transient stability assessment</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung transient stability assessment pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada transient stability assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme transient stability assessment langkah demi langkah") dan subbab berikutnya ("Penerapan transient stability assessment pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme transient stability assessment langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan transient stability assessment pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada transient stability assessment dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan transient stability assessment pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian besaran dan hubungan kunci pada transient stability assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil transient stability assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan transient stability assessment pada kasus nyata dalam besaran dan hubungan kunci pada transient stability assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — transient stability assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada transient stability assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada transient stability assessment. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung transient stability assessment") dan subbab berikutnya ("Pertanyaan terbuka terkait transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada transient stability assessment dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada transient stability assessment, kekeliruan khas pembaca adalah tertukar antara transient stability assessment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian besaran dan hubungan kunci pada transient stability assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai transient stability assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait transient stability assessment dalam besaran dan hubungan kunci pada transient stability assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada transient stability assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan transient stability assessment pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan transient stability assessment pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada transient stability assessment dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian besaran dan hubungan kunci pada transient stability assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok transient stability assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam transient stability assessment dalam besaran dan hubungan kunci pada transient stability assessment</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti transient stability assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur transient stability assessment diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi transient stability assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus transient stability assessment dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada transient stability assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data transient stability assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang transient stability assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada transient stability assessment. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada transient stability assessment untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang swing equation". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil transient stability assessment sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Batas keabsahan uraian tentang swing equation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme swing equation langkah demi langkah; Penerapan swing equation pada kasus nyata; Salah tafsir yang lazim mengenai swing equation; Pertanyaan terbuka terkait swing equation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang swing equation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme swing equation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian batas keabsahan uraian tentang swing equation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok swing equation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme swing equation langkah demi langkah dalam batas keabsahan uraian tentang swing equation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan swing equation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, swing equation meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang swing equation. Ke depan, hasilnya diteruskan ke "Penerapan swing equation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang swing equation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada swing equation, kekeliruan khas pembaca adalah tertukar antara swing equation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan swing equation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian batas keabsahan uraian tentang swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan swing equation pada kasus nyata dalam batas keabsahan uraian tentang swing equation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti swing equation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur swing equation diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi swing equation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus swing equation dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada swing equation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data swing equation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang swing equation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang swing equation. Ruang subbab sebelumnya ("Mekanisme swing equation langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme swing equation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil swing equation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada swing equation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang swing equation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ETAP mensimulasikan aliran beban dan hubung singkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian batas keabsahan uraian tentang swing equation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil swing equation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai swing equation dalam batas keabsahan uraian tentang swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (swing equation) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang swing equation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang swing equation. Ruang subbab sebelumnya ("Penerapan swing equation pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan swing equation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang swing equation dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada swing equation, kekeliruan khas pembaca adalah tertukar antara swing equation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian batas keabsahan uraian tentang swing equation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok swing equation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait swing equation dalam batas keabsahan uraian tentang swing equation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (swing equation) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang swing equation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang swing equation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai swing equation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang swing equation dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian batas keabsahan uraian tentang swing equation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai swing equation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan swing equation dalam batas keabsahan uraian tentang swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah swing equation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks swing equation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada swing equation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang swing equation yang memuat swing equation: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada swing equation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada swing equation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada swing equation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang swing equation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait swing equation") dan subbab berikutnya ("Sintesis sementara mengenai swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada swing equation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian batas keabsahan uraian tentang swing equation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai swing equation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai swing equation dalam batas keabsahan uraian tentang swing equation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti swing equation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur swing equation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi swing equation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus swing equation dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada swing equation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data swing equation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang swing equation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang swing equation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang swing equation untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami time domain simulation". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil swing equation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Perbandingan pendekatan dalam memahami time domain simulation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian time domain simulation dan kedudukannya dalam bab ini; Mekanisme time domain simulation langkah demi langkah; Batas keabsahan dan kegagalan model time domain simulation; Pertanyaan terbuka terkait time domain simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami time domain simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian time domain simulation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian time domain simulation dalam perbandingan pendekatan dalam memahami time domain simulation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami time domain simulation. Ruang subbab berikutnya ("Mekanisme time domain simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, time domain simulation meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami time domain simulation. Ke depan, hasilnya diteruskan ke "Mekanisme time domain simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme time domain simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme time domain simulation langkah demi langkah dalam perbandingan pendekatan dalam memahami time domain simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian time domain simulation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian time domain simulation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada time domain simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami time domain simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami time domain simulation</li>
    <li>Pokok kegagalan model time domain simulation pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami time domain simulation. Ruang subbab sebelumnya ("Mekanisme time domain simulation langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme time domain simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait time domain simulation dalam perbandingan pendekatan dalam memahami time domain simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model time domain simulation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan time domain simulation dalam perbandingan pendekatan dalam memahami time domain simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami time domain simulation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait time domain simulation") dan subbab berikutnya ("Sintesis sementara mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami time domain simulation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai time domain simulation dalam perbandingan pendekatan dalam memahami time domain simulation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami time domain simulation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami time domain simulation untuk dipakai pada bab berikutnya, "Bukti dan data mengenai transient stability assessment". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Bukti dan data mengenai transient stability assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian transient stability assessment dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar transient stability assessment; Batas keabsahan dan kegagalan model transient stability assessment; Salah tafsir yang lazim mengenai transient stability assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai transient stability assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian transient stability assessment dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian bukti dan data mengenai transient stability assessment. Pada akhir subbab, pembaca sanggup membedakan transient stability assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai transient stability assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian transient stability assessment dalam bukti dan data mengenai transient stability assessment</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — transient stability assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai transient stability assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai transient stability assessment. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, transient stability assessment meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai transient stability assessment. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai transient stability assessment dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian bukti dan data mengenai transient stability assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok transient stability assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai transient stability assessment</li>
    <li>Pokok hubungan dasar transient stability assessment pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti transient stability assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (transient stability assessment) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai transient stability assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur transient stability assessment diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi transient stability assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus transient stability assessment dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada transient stability assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data transient stability assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang transient stability assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai transient stability assessment. Ruang subbab sebelumnya ("Pengertian transient stability assessment dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian transient stability assessment dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil transient stability assessment sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada transient stability assessment rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai transient stability assessment. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian bukti dan data mengenai transient stability assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil transient stability assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai transient stability assessment</li>
    <li>Pokok kegagalan model transient stability assessment pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti transient stability assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — transient stability assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai transient stability assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur transient stability assessment diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi transient stability assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus transient stability assessment dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada transient stability assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data transient stability assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang transient stability assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai transient stability assessment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar transient stability assessment") dan subbab berikutnya ("Salah tafsir yang lazim mengenai transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil transient stability assessment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian bukti dan data mengenai transient stability assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai transient stability assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai transient stability assessment dalam bukti dan data mengenai transient stability assessment</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: transient stability assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — transient stability assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai transient stability assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada transient stability assessment bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal transient stability assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai transient stability assessment diambil kasus yang memuat transient stability assessment, lalu transient stability assessment dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data transient stability assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga transient stability assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai transient stability assessment. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model transient stability assessment") dan subbab berikutnya ("Pertanyaan terbuka terkait transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai transient stability assessment dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada transient stability assessment, kekeliruan khas pembaca adalah tertukar antara transient stability assessment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian bukti dan data mengenai transient stability assessment. Pada akhir subbab, pembaca sanggup membedakan transient stability assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai transient stability assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait transient stability assessment dalam bukti dan data mengenai transient stability assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti transient stability assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (transient stability assessment) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai transient stability assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur transient stability assessment diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi transient stability assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus transient stability assessment dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada transient stability assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data transient stability assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang transient stability assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai transient stability assessment. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai transient stability assessment") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam transient stability assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil transient stability assessment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam transient stability assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan transient stability assessment secara tepat dalam rangkaian bukti dan data mengenai transient stability assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok transient stability assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam transient stability assessment dalam bukti dan data mengenai transient stability assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti transient stability assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (transient stability assessment) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai transient stability assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur transient stability assessment diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi transient stability assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus transient stability assessment dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada transient stability assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data transient stability assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang transient stability assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai transient stability assessment. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait transient stability assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait transient stability assessment" sebagai bekal masuk; tanpa bekal itu, transient stability assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai transient stability assessment untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang equal-area criterion". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil transient stability assessment sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Batas keabsahan uraian tentang equal-area criterion</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar equal-area criterion; Bukti, data, dan contoh pendukung equal-area criterion; Penerapan equal-area criterion pada kasus nyata; Batas keabsahan dan kegagalan model equal-area criterion. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang equal-area criterion sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian batas keabsahan uraian tentang equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang equal-area criterion</li>
    <li>Pokok hubungan dasar equal-area criterion pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (equal-area criterion) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang equal-area criterion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang equal-area criterion. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, equal-area criterion meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang equal-area criterion. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang equal-area criterion dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada equal-area criterion, kekeliruan khas pembaca adalah tertukar antara equal-area criterion dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian batas keabsahan uraian tentang equal-area criterion. Pada akhir subbab, pembaca sanggup membedakan equal-area criterion dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang equal-area criterion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang equal-area criterion</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung equal-area criterion pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang equal-area criterion. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar equal-area criterion") dan subbab berikutnya ("Penerapan equal-area criterion pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan equal-area criterion pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan equal-area criterion pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian batas keabsahan uraian tentang equal-area criterion. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok equal-area criterion tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan equal-area criterion pada kasus nyata dalam batas keabsahan uraian tentang equal-area criterion</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (equal-area criterion) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang equal-area criterion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang equal-area criterion. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung equal-area criterion") dan subbab berikutnya ("Batas keabsahan dan kegagalan model equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang equal-area criterion dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada equal-area criterion, kekeliruan khas pembaca adalah tertukar antara equal-area criterion dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian batas keabsahan uraian tentang equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang equal-area criterion</li>
    <li>Pokok kegagalan model equal-area criterion pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang equal-area criterion. Ruang subbab sebelumnya ("Penerapan equal-area criterion pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan equal-area criterion pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian batas keabsahan uraian tentang equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait equal-area criterion dalam batas keabsahan uraian tentang equal-area criterion</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah equal-area criterion, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks equal-area criterion.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada equal-area criterion, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang equal-area criterion yang memuat equal-area criterion: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada equal-area criterion baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada equal-area criterion diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada equal-area criterion, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang equal-area criterion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model equal-area criterion") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian batas keabsahan uraian tentang equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan equal-area criterion dalam batas keabsahan uraian tentang equal-area criterion</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (equal-area criterion) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang equal-area criterion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang equal-area criterion. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait equal-area criterion") dan subbab berikutnya ("Sintesis sementara mengenai equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang equal-area criterion dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada equal-area criterion, kekeliruan khas pembaca adalah tertukar antara equal-area criterion dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian batas keabsahan uraian tentang equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai equal-area criterion dalam batas keabsahan uraian tentang equal-area criterion</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (equal-area criterion) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang equal-area criterion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang equal-area criterion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang equal-area criterion untuk dipakai pada bab berikutnya, "Pendalaman: time domain simulation". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: time domain simulation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian time domain simulation dan kedudukannya dalam bab ini; Mekanisme time domain simulation langkah demi langkah; Penerapan time domain simulation pada kasus nyata; Salah tafsir yang lazim mengenai time domain simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: time domain simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian time domain simulation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian pendalaman: time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian time domain simulation dalam pendalaman: time domain simulation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: time domain simulation. Ruang subbab berikutnya ("Mekanisme time domain simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, time domain simulation meletakkan bekal bagi seluruh rangkaian pendalaman: time domain simulation. Ke depan, hasilnya diteruskan ke "Mekanisme time domain simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme time domain simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian pendalaman: time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme time domain simulation langkah demi langkah dalam pendalaman: time domain simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian time domain simulation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan time domain simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian time domain simulation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan time domain simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada time domain simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan time domain simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian pendalaman: time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan time domain simulation pada kasus nyata dalam pendalaman: time domain simulation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: time domain simulation. Ruang subbab sebelumnya ("Mekanisme time domain simulation langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme time domain simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pendalaman: time domain simulation dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian pendalaman: time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai time domain simulation dalam pendalaman: time domain simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan time domain simulation pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan time domain simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada time domain simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: time domain simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian pendalaman: time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait time domain simulation dalam pendalaman: time domain simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: time domain simulation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai time domain simulation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian pendalaman: time domain simulation. Pada akhir subbab, pembaca sanggup membedakan time domain simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: time domain simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan time domain simulation dalam pendalaman: time domain simulation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada pendalaman: time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: time domain simulation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: time domain simulation untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar swing equation". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada time domain simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pertanyaan terbuka seputar swing equation</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme swing equation langkah demi langkah; Penerapan swing equation pada kasus nyata; Batas keabsahan dan kegagalan model swing equation; Teknik pengukuran yang terkait dengan swing equation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar swing equation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme swing equation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian pertanyaan terbuka seputar swing equation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil swing equation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme swing equation langkah demi langkah dalam pertanyaan terbuka seputar swing equation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah swing equation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks swing equation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada swing equation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar swing equation yang memuat swing equation: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada swing equation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada swing equation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada swing equation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan swing equation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, swing equation meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar swing equation. Ke depan, hasilnya diteruskan ke "Penerapan swing equation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada swing equation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan swing equation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian pertanyaan terbuka seputar swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan swing equation pada kasus nyata dalam pertanyaan terbuka seputar swing equation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme swing equation langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme swing equation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar swing equation dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada swing equation, kekeliruan khas pembaca adalah tertukar antara swing equation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian pertanyaan terbuka seputar swing equation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai swing equation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar swing equation</li>
    <li>Pokok kegagalan model swing equation pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (swing equation) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar swing equation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar swing equation. Ruang subbab sebelumnya ("Penerapan swing equation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan swing equation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar swing equation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian pertanyaan terbuka seputar swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan swing equation dalam pertanyaan terbuka seputar swing equation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar swing equation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model swing equation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar swing equation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada swing equation, kekeliruan khas pembaca adalah tertukar antara swing equation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian pertanyaan terbuka seputar swing equation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil swing equation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam swing equation dalam pertanyaan terbuka seputar swing equation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah swing equation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (swing equation) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar swing equation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks swing equation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada swing equation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar swing equation yang memuat swing equation: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada swing equation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada swing equation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada swing equation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar swing equation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar swing equation untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada time domain simulation". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Besaran dan hubungan kunci pada time domain simulation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian time domain simulation dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar time domain simulation; Bukti, data, dan contoh pendukung time domain simulation; Batas keabsahan dan kegagalan model time domain simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada time domain simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian time domain simulation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian besaran dan hubungan kunci pada time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian time domain simulation dalam besaran dan hubungan kunci pada time domain simulation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada time domain simulation. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, time domain simulation meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada time domain simulation. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian besaran dan hubungan kunci pada time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada time domain simulation</li>
    <li>Pokok hubungan dasar time domain simulation pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian time domain simulation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian time domain simulation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada time domain simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian besaran dan hubungan kunci pada time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada time domain simulation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung time domain simulation pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada time domain simulation. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar time domain simulation") dan subbab berikutnya ("Batas keabsahan dan kegagalan model time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian besaran dan hubungan kunci pada time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada time domain simulation</li>
    <li>Pokok kegagalan model time domain simulation pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada time domain simulation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung time domain simulation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian besaran dan hubungan kunci pada time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai time domain simulation dalam besaran dan hubungan kunci pada time domain simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada time domain simulation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model time domain simulation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada time domain simulation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian besaran dan hubungan kunci pada time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang time domain simulation dalam besaran dan hubungan kunci pada time domain simulation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada time domain simulation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai time domain simulation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian besaran dan hubungan kunci pada time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan time domain simulation dalam besaran dan hubungan kunci pada time domain simulation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — time domain simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada time domain simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada time domain simulation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada time domain simulation untuk dipakai pada bab berikutnya, "Pendalaman: equal-area criterion". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada time domain simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: equal-area criterion</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian equal-area criterion dan kedudukannya dalam bab ini; Penerapan equal-area criterion pada kasus nyata; Batas keabsahan dan kegagalan model equal-area criterion; Pertanyaan terbuka terkait equal-area criterion. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: equal-area criterion sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian equal-area criterion dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian pendalaman: equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian equal-area criterion dalam pendalaman: equal-area criterion</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah equal-area criterion, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks equal-area criterion.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada equal-area criterion, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: equal-area criterion yang memuat equal-area criterion: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada equal-area criterion baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada equal-area criterion diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada equal-area criterion, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: equal-area criterion. Ruang subbab berikutnya ("Penerapan equal-area criterion pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, equal-area criterion meletakkan bekal bagi seluruh rangkaian pendalaman: equal-area criterion. Ke depan, hasilnya diteruskan ke "Penerapan equal-area criterion pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan equal-area criterion pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian pendalaman: equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan equal-area criterion pada kasus nyata dalam pendalaman: equal-area criterion</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: equal-area criterion. Ruang subbab sebelumnya ("Pengertian equal-area criterion dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian equal-area criterion dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada equal-area criterion rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: equal-area criterion. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian pendalaman: equal-area criterion. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok equal-area criterion tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: equal-area criterion</li>
    <li>Pokok kegagalan model equal-area criterion pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: equal-area criterion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan equal-area criterion pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan equal-area criterion pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian pendalaman: equal-area criterion. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok equal-area criterion tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait equal-area criterion dalam pendalaman: equal-area criterion</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: equal-area criterion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model equal-area criterion") dan subbab berikutnya ("Sejarah singkat pemahaman tentang equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian pendalaman: equal-area criterion. Pada akhir subbab, pembaca sanggup membedakan equal-area criterion dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: equal-area criterion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang equal-area criterion dalam pendalaman: equal-area criterion</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah equal-area criterion, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks equal-area criterion.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada equal-area criterion, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: equal-area criterion yang memuat equal-area criterion: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada equal-area criterion baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada equal-area criterion diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada equal-area criterion, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: equal-area criterion. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait equal-area criterion") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian pendalaman: equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam equal-area criterion dalam pendalaman: equal-area criterion</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah equal-area criterion, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks equal-area criterion.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada equal-area criterion, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: equal-area criterion yang memuat equal-area criterion: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada equal-area criterion baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada equal-area criterion diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada equal-area criterion, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: equal-area criterion. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: equal-area criterion untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan time domain simulation". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Contoh penerapan gagasan time domain simulation</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar time domain simulation; Penerapan time domain simulation pada kasus nyata; Salah tafsir yang lazim mengenai time domain simulation; Sejarah singkat pemahaman tentang time domain simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan time domain simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian contoh penerapan gagasan time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan time domain simulation</li>
    <li>Pokok hubungan dasar time domain simulation pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan time domain simulation. Ruang subbab berikutnya ("Penerapan time domain simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, time domain simulation meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan time domain simulation. Ke depan, hasilnya diteruskan ke "Penerapan time domain simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada time domain simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan time domain simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan time domain simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian contoh penerapan gagasan time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan time domain simulation pada kasus nyata dalam contoh penerapan gagasan time domain simulation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan time domain simulation. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar time domain simulation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan time domain simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian contoh penerapan gagasan time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai time domain simulation dalam contoh penerapan gagasan time domain simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan time domain simulation. Ruang subbab sebelumnya ("Penerapan time domain simulation pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan time domain simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada time domain simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian contoh penerapan gagasan time domain simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil time domain simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang time domain simulation dalam contoh penerapan gagasan time domain simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti time domain simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur time domain simulation diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi time domain simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus time domain simulation dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada time domain simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data time domain simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang time domain simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai time domain simulation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil time domain simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian contoh penerapan gagasan time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan time domain simulation dalam contoh penerapan gagasan time domain simulation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan time domain simulation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang time domain simulation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan time domain simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada time domain simulation, kekeliruan khas pembaca adalah tertukar antara time domain simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian contoh penerapan gagasan time domain simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai time domain simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam time domain simulation dalam contoh penerapan gagasan time domain simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: time domain simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — time domain simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan time domain simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada time domain simulation bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal time domain simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan time domain simulation diambil kasus yang memuat time domain simulation, lalu time domain simulation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data time domain simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga time domain simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan time domain simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan time domain simulation") dan subbab berikutnya ("Sintesis sementara mengenai time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai time domain simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan time domain simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai time domain simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan time domain simulation secara tepat dalam rangkaian contoh penerapan gagasan time domain simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok time domain simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai time domain simulation dalam contoh penerapan gagasan time domain simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah time domain simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (time domain simulation) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan time domain simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks time domain simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada time domain simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan time domain simulation yang memuat time domain simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada time domain simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada time domain simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada time domain simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan time domain simulation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam time domain simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam time domain simulation" sebagai bekal masuk; tanpa bekal itu, time domain simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan time domain simulation untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada equal-area criterion". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Parameter penentu dan sensitivitasnya pada equal-area criterion</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme equal-area criterion langkah demi langkah; Bukti, data, dan contoh pendukung equal-area criterion; Penerapan equal-area criterion pada kasus nyata; Batas keabsahan dan kegagalan model equal-area criterion. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada equal-area criterion sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme equal-area criterion langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme equal-area criterion langkah demi langkah dalam parameter penentu dan sensitivitasnya pada equal-area criterion</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (equal-area criterion) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada equal-area criterion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, equal-area criterion meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada equal-area criterion. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada equal-area criterion rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada equal-area criterion</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung equal-area criterion pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Ruang subbab sebelumnya ("Mekanisme equal-area criterion langkah demi langkah") dan subbab berikutnya ("Penerapan equal-area criterion pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme equal-area criterion langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan equal-area criterion pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada equal-area criterion dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan equal-area criterion pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan equal-area criterion pada kasus nyata dalam parameter penentu dan sensitivitasnya pada equal-area criterion</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah equal-area criterion, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (equal-area criterion) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada equal-area criterion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks equal-area criterion.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada equal-area criterion, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada equal-area criterion yang memuat equal-area criterion: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada equal-area criterion baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada equal-area criterion diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada equal-area criterion, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung equal-area criterion") dan subbab berikutnya ("Batas keabsahan dan kegagalan model equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada equal-area criterion ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada equal-area criterion. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil equal-area criterion dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada equal-area criterion</li>
    <li>Pokok kegagalan model equal-area criterion pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti equal-area criterion sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — equal-area criterion — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur equal-area criterion diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi equal-area criterion pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus equal-area criterion dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada equal-area criterion, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data equal-area criterion yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang equal-area criterion dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Ruang subbab sebelumnya ("Penerapan equal-area criterion pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan equal-area criterion pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil equal-area criterion sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada equal-area criterion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai equal-area criterion — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang equal-area criterion dalam parameter penentu dan sensitivitasnya pada equal-area criterion</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada equal-area criterion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model equal-area criterion") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan equal-area criterion", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada equal-area criterion dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan equal-area criterion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan equal-area criterion secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada equal-area criterion. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok equal-area criterion tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan equal-area criterion dalam parameter penentu dan sensitivitasnya pada equal-area criterion</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: equal-area criterion dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — equal-area criterion — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada equal-area criterion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada equal-area criterion bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal equal-area criterion dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada equal-area criterion diambil kasus yang memuat equal-area criterion, lalu equal-area criterion dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data equal-area criterion dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga equal-area criterion harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada equal-area criterion. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang equal-area criterion") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang equal-area criterion" sebagai bekal masuk; tanpa bekal itu, equal-area criterion kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada equal-area criterion untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang critical clearing angle". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada equal-area criterion dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada equal-area criterion, kekeliruan khas pembaca adalah tertukar antara equal-area criterion dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Salah tafsir yang lazim tentang critical clearing angle</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian critical clearing angle dan kedudukannya dalam bab ini; Mekanisme critical clearing angle langkah demi langkah; Penerapan critical clearing angle pada kasus nyata; Salah tafsir yang lazim mengenai critical clearing angle. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang critical clearing angle sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian critical clearing angle dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian salah tafsir yang lazim tentang critical clearing angle. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil critical clearing angle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian critical clearing angle dalam salah tafsir yang lazim tentang critical clearing angle</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah critical clearing angle, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — critical clearing angle — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang critical clearing angle, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks critical clearing angle.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada critical clearing angle, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang critical clearing angle yang memuat critical clearing angle: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada critical clearing angle baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada critical clearing angle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada critical clearing angle, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang critical clearing angle dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme critical clearing angle langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, critical clearing angle meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang critical clearing angle. Ke depan, hasilnya diteruskan ke "Mekanisme critical clearing angle langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme critical clearing angle langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian salah tafsir yang lazim tentang critical clearing angle. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok critical clearing angle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme critical clearing angle langkah demi langkah dalam salah tafsir yang lazim tentang critical clearing angle</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: critical clearing angle dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (critical clearing angle) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang critical clearing angle umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada critical clearing angle bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal critical clearing angle dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang critical clearing angle diambil kasus yang memuat critical clearing angle, lalu critical clearing angle dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data critical clearing angle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga critical clearing angle harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang critical clearing angle dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian critical clearing angle dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan critical clearing angle pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian critical clearing angle dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan critical clearing angle pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang critical clearing angle dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada critical clearing angle, kekeliruan khas pembaca adalah tertukar antara critical clearing angle dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan critical clearing angle pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian salah tafsir yang lazim tentang critical clearing angle. Pada akhir subbab, pembaca sanggup membedakan critical clearing angle dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang critical clearing angle.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan critical clearing angle pada kasus nyata dalam salah tafsir yang lazim tentang critical clearing angle</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah critical clearing angle, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — critical clearing angle — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang critical clearing angle. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks critical clearing angle.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada critical clearing angle, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang critical clearing angle yang memuat critical clearing angle: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada critical clearing angle baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada critical clearing angle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada critical clearing angle, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang critical clearing angle dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme critical clearing angle langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme critical clearing angle langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai critical clearing angle", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada critical clearing angle ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai critical clearing angle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian salah tafsir yang lazim tentang critical clearing angle. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil critical clearing angle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai critical clearing angle dalam salah tafsir yang lazim tentang critical clearing angle</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: critical clearing angle dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — critical clearing angle — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang critical clearing angle, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada critical clearing angle bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal critical clearing angle dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang critical clearing angle diambil kasus yang memuat critical clearing angle, lalu critical clearing angle dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data critical clearing angle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga critical clearing angle harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang critical clearing angle. Ruang subbab sebelumnya ("Penerapan critical clearing angle pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan critical clearing angle pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang critical clearing angle", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang critical clearing angle dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada critical clearing angle, kekeliruan khas pembaca adalah tertukar antara critical clearing angle dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang critical clearing angle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan critical clearing angle secara tepat dalam rangkaian salah tafsir yang lazim tentang critical clearing angle. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil critical clearing angle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang critical clearing angle dalam salah tafsir yang lazim tentang critical clearing angle</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: critical clearing angle dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (critical clearing angle) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang critical clearing angle umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada critical clearing angle bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal critical clearing angle dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang critical clearing angle diambil kasus yang memuat critical clearing angle, lalu critical clearing angle dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data critical clearing angle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga critical clearing angle harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang critical clearing angle. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai critical clearing angle") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai critical clearing angle" sebagai bekal masuk; tanpa bekal itu, critical clearing angle kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang critical clearing angle untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang swing equation". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang critical clearing angle dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Salah tafsir yang lazim tentang swing equation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme swing equation langkah demi langkah; Pertanyaan terbuka terkait swing equation; Sejarah singkat pemahaman tentang swing equation; Teknik pengukuran yang terkait dengan swing equation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang swing equation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme swing equation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian salah tafsir yang lazim tentang swing equation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok swing equation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme swing equation langkah demi langkah dalam salah tafsir yang lazim tentang swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti swing equation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur swing equation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi swing equation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus swing equation dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada swing equation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data swing equation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang swing equation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang swing equation. Ruang subbab berikutnya ("Pertanyaan terbuka terkait swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, swing equation meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang swing equation. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil swing equation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada swing equation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang swing equation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian salah tafsir yang lazim tentang swing equation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai swing equation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait swing equation dalam salah tafsir yang lazim tentang swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah swing equation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks swing equation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada swing equation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang swing equation yang memuat swing equation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada swing equation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada swing equation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada swing equation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang swing equation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme swing equation langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme swing equation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian salah tafsir yang lazim tentang swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang swing equation dalam salah tafsir yang lazim tentang swing equation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti swing equation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — swing equation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang swing equation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur swing equation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi swing equation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus swing equation dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada swing equation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data swing equation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang swing equation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang swing equation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait swing equation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil swing equation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian salah tafsir yang lazim tentang swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan swing equation dalam salah tafsir yang lazim tentang swing equation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang swing equation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang swing equation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam swing equation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang swing equation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada swing equation, kekeliruan khas pembaca adalah tertukar antara swing equation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam swing equation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan swing equation secara tepat dalam rangkaian salah tafsir yang lazim tentang swing equation. Pada akhir subbab, pembaca sanggup membedakan swing equation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang swing equation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam swing equation dalam salah tafsir yang lazim tentang swing equation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: swing equation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — swing equation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang swing equation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada swing equation bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal swing equation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang swing equation diambil kasus yang memuat swing equation, lalu swing equation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data swing equation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga swing equation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang swing equation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan swing equation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan swing equation" sebagai bekal masuk; tanpa bekal itu, swing equation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang swing equation untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang swing equation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Stabilitas Sistem Tenaga: Transient Stability" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ETAP mensimulasikan aliran beban dan hubung singkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: stabilitas Sistem Tenaga: Transient Stability. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Analisis Sistem Tenaga. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
