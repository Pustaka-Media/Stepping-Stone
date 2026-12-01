<h1>Konverter DC-DC: Buck, Boost, dan Buck-Boost</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Buck (step-down); boost (step-up); buck-boost (inverter); switching frequency; inductor sizing; IC controllers (LM2576, MP1584). TIDAK membahas inverter AC (dibahas di Buku 21, rumpun Elektronika Daya)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost dengan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem PWM mengatur lebar pulsa pada frekuensi tetap pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem induktor dan kapasitor menyaring riak keluaran konverter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: konverter DC-DC: Buck, Boost, dan Buck-Boost untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami buck (step-down)". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan pendekatan dalam memahami buck (step-down)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian buck (step-down) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model buck (step-down); Salah tafsir yang lazim mengenai buck (step-down); Sejarah singkat pemahaman tentang buck (step-down). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami buck (step-down) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian buck (step-down) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian buck (step-down) dalam perbandingan pendekatan dalam memahami buck (step-down)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, buck (step-down) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami buck (step-down). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami buck (step-down)</li>
    <li>Pokok kegagalan model buck (step-down) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami buck (step-down). Ruang subbab sebelumnya ("Pengertian buck (step-down) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian buck (step-down) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami buck (step-down) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami buck (step-down). Pada akhir subbab, pembaca sanggup membedakan buck (step-down) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami buck (step-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai buck (step-down) dalam perbandingan pendekatan dalam memahami buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model buck (step-down)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada buck (step-down) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami buck (step-down). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok buck (step-down) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang buck (step-down) dalam perbandingan pendekatan dalam memahami buck (step-down)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami buck (step-down). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai buck (step-down)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan buck (step-down) dalam perbandingan pendekatan dalam memahami buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang buck (step-down)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem induktor dan kapasitor menyaring riak keluaran konverter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada buck (step-down) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PWM mengatur lebar pulsa pada frekuensi tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam buck (step-down) dalam perbandingan pendekatan dalam memahami buck (step-down)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem PWM mengatur lebar pulsa pada frekuensi tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami buck (step-down). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan buck (step-down)") dan subbab berikutnya ("Sintesis sementara mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami buck (step-down) dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami buck (step-down). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok buck (step-down) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai buck (step-down) dalam perbandingan pendekatan dalam memahami buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami buck (step-down) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami inductor sizing". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem PWM mengatur lebar pulsa pada frekuensi tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perbandingan pendekatan dalam memahami inductor sizing</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian inductor sizing dan kedudukannya dalam bab ini; Mekanisme inductor sizing langkah demi langkah; Bukti, data, dan contoh pendukung inductor sizing; Penerapan inductor sizing pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami inductor sizing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian inductor sizing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami inductor sizing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai inductor sizing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian inductor sizing dalam perbandingan pendekatan dalam memahami inductor sizing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: inductor sizing dipahami mengikuti pakem kelompok Elektronika Daya — induktor dan kapasitor menyaring riak keluaran konverter. Istilah penyusunnya — inductor sizing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami inductor sizing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada inductor sizing bertumpu pada pakem kelompok ini: PWM mengatur lebar pulsa pada frekuensi tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal inductor sizing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami inductor sizing diambil kasus yang memuat inductor sizing, lalu inductor sizing dikerjakan mengikuti pakem konverter buck: Vo = D x Vin lewat duty cycle sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data inductor sizing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga inductor sizing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami inductor sizing. Ruang subbab berikutnya ("Mekanisme inductor sizing langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, inductor sizing meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami inductor sizing. Ke depan, hasilnya diteruskan ke "Mekanisme inductor sizing langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami inductor sizing dengan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme inductor sizing langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami inductor sizing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil inductor sizing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme inductor sizing langkah demi langkah dalam perbandingan pendekatan dalam memahami inductor sizing</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti inductor sizing sebagaimana dirumuskan pakem kelompok Elektronika Daya: induktor dan kapasitor menyaring riak keluaran konverter. Pembaca dikenalkan pada kosakata pokoknya — inductor sizing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami inductor sizing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur inductor sizing diringkas oleh pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi inductor sizing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus inductor sizing dari awal sampai akhir: rumusan soal, penerapan pakem konverter buck: Vo = D x Vin lewat duty cycle pada inductor sizing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data inductor sizing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang inductor sizing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami inductor sizing. Ruang subbab sebelumnya ("Pengertian inductor sizing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian inductor sizing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil inductor sizing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada inductor sizing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami inductor sizing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami inductor sizing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok inductor sizing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami inductor sizing</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung inductor sizing pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: inductor sizing dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (inductor sizing) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami inductor sizing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada inductor sizing bertumpu pada pakem kelompok ini: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal inductor sizing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami inductor sizing diambil kasus yang memuat inductor sizing, lalu inductor sizing dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data inductor sizing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga inductor sizing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami inductor sizing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme inductor sizing langkah demi langkah") dan subbab berikutnya ("Penerapan inductor sizing pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme inductor sizing langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan inductor sizing pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami inductor sizing dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan inductor sizing pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami inductor sizing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil inductor sizing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan inductor sizing pada kasus nyata dalam perbandingan pendekatan dalam memahami inductor sizing</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah inductor sizing, dibaca persis dalam pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Pembaca dikenalkan pada kosakata pokoknya — inductor sizing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami inductor sizing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks inductor sizing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada inductor sizing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami inductor sizing yang memuat inductor sizing: diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada inductor sizing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada inductor sizing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada inductor sizing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami inductor sizing. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung inductor sizing") dan subbab berikutnya ("Batas keabsahan dan kegagalan model inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung inductor sizing" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem induktor dan kapasitor menyaring riak keluaran konverter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada inductor sizing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PWM mengatur lebar pulsa pada frekuensi tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami inductor sizing. Pada akhir subbab, pembaca sanggup membedakan inductor sizing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami inductor sizing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami inductor sizing</li>
    <li>Pokok kegagalan model inductor sizing pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah inductor sizing, dibaca persis dalam pakem kelompok Elektronika Daya: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Pembaca dikenalkan pada kosakata pokoknya — inductor sizing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami inductor sizing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konverter buck: Vo = D x Vin lewat duty cycle. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks inductor sizing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada inductor sizing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami inductor sizing yang memuat inductor sizing: diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada inductor sizing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada inductor sizing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada inductor sizing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami inductor sizing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan inductor sizing pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan inductor sizing pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami inductor sizing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil inductor sizing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam inductor sizing dalam perbandingan pendekatan dalam memahami inductor sizing</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti inductor sizing sebagaimana dirumuskan pakem kelompok Elektronika Daya: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Unsur istilah yang menyusunnya (inductor sizing) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami inductor sizing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur inductor sizing diringkas oleh pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi inductor sizing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus inductor sizing dari awal sampai akhir: rumusan soal, penerapan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda pada inductor sizing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data inductor sizing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang inductor sizing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami inductor sizing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model inductor sizing" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami inductor sizing untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil inductor sizing sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584); Penerapan IC controllers (LM2576, MP1584) pada kasus nyata; Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IC controllers (LM2576 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IC controllers (LM2576 dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Unsur istilah yang menyusunnya (IC controllers (LM2576; MP1584)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IC controllers (LM2576, MP1584) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Pada akhir subbab, pembaca sanggup membedakan IC controllers (LM2576 dari MP1584) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</li>
    <li>Pokok hubungan dasar IC controllers (LM2576 pada subbab ini</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — PWM mengatur lebar pulsa pada frekuensi tetap. Pembaca dikenalkan pada kosakata pokoknya — IC controllers (LM2576; MP1584) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan IC controllers (LM2576, MP1584) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan IC controllers (LM2576, MP1584) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) dengan pakem konverter buck: Vo = D x Vin lewat duty cycle; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IC controllers (LM2576, MP1584), kekeliruan khas pembaca adalah tertukar antara IC controllers (LM2576 dan MP1584), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan IC controllers (LM2576, MP1584) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IC controllers (LM2576 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IC controllers (LM2576 dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Pembaca dikenalkan pada kosakata pokoknya — IC controllers (LM2576; MP1584) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: PWM mengatur lebar pulsa pada frekuensi tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IC controllers (LM2576, MP1584), kekeliruan khas pembaca adalah tertukar antara IC controllers (LM2576 dan MP1584), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IC controllers (LM2576 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</li>
    <li>Pokok kegagalan model IC controllers (LM2576 pada subbab ini</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IC controllers (LM2576, MP1584) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IC controllers (LM2576, MP1584) diringkas oleh pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IC controllers (LM2576, MP1584) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IC controllers (LM2576 dari awal sampai akhir: rumusan soal, penerapan pakem PWM mengatur lebar pulsa pada frekuensi tetap pada IC controllers (LM2576, MP1584), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IC controllers (LM2576 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IC controllers (LM2576, MP1584) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan IC controllers (LM2576, MP1584) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IC controllers (LM2576, MP1584) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IC controllers (LM2576, MP1584) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IC controllers (LM2576 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IC controllers (LM2576 dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Pembaca dikenalkan pada kosakata pokoknya — IC controllers (LM2576; MP1584) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem PWM mengatur lebar pulsa pada frekuensi tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IC controllers (LM2576, MP1584), kekeliruan khas pembaca adalah tertukar antara IC controllers (LM2576 dan MP1584), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Pada akhir subbab, pembaca sanggup membedakan IC controllers (LM2576 dari MP1584) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam IC controllers (LM2576 dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IC controllers (LM2576, MP1584) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IC controllers (LM2576, MP1584) diringkas oleh pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IC controllers (LM2576, MP1584) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IC controllers (LM2576 dari awal sampai akhir: rumusan soal, penerapan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda pada IC controllers (LM2576, MP1584), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IC controllers (LM2576 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IC controllers (LM2576, MP1584) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Sintesis sementara mengenai IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IC controllers (LM2576, MP1584) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IC controllers (LM2576 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IC controllers (LM2576 dalam sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IC controllers (LM2576, MP1584) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — IC controllers (LM2576; MP1584) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IC controllers (LM2576, MP1584) diringkas oleh pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IC controllers (LM2576, MP1584) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IC controllers (LM2576 dari awal sampai akhir: rumusan soal, penerapan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda pada IC controllers (LM2576, MP1584), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IC controllers (LM2576 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IC controllers (LM2576, MP1584) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang IC controllers (LM2576, MP1584) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan boost (step-up)". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IC controllers (LM2576, MP1584) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh penerapan gagasan boost (step-up)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian boost (step-up) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar boost (step-up); Penerapan boost (step-up) pada kasus nyata; Salah tafsir yang lazim mengenai boost (step-up). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan boost (step-up) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian boost (step-up) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian contoh penerapan gagasan boost (step-up). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian boost (step-up) dalam contoh penerapan gagasan boost (step-up)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Unsur istilah yang menyusunnya (boost (step-up)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan boost (step-up) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan boost (step-up) diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan boost (step-up) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boost (step-up) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan boost (step-up). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan boost (step-up) dengan pakem konverter buck: Vo = D x Vin lewat duty cycle; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian contoh penerapan gagasan boost (step-up). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan boost (step-up)</li>
    <li>Pokok hubungan dasar boost (step-up) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Unsur istilah yang menyusunnya (boost (step-up)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan boost (step-up) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan boost (step-up) yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan boost (step-up). Ruang subbab sebelumnya ("Pengertian boost (step-up) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan boost (step-up) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian boost (step-up) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan boost (step-up) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada boost (step-up) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (induktor dan kapasitor menyaring riak keluaran konverter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan boost (step-up) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian contoh penerapan gagasan boost (step-up). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boost (step-up) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan boost (step-up) pada kasus nyata dalam contoh penerapan gagasan boost (step-up)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — induktor dan kapasitor menyaring riak keluaran konverter. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan boost (step-up). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: PWM mengatur lebar pulsa pada frekuensi tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan boost (step-up) diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan boost (step-up). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar boost (step-up)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan boost (step-up) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boost (step-up), kekeliruan khas pembaca adalah tertukar antara boost (step-up) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian contoh penerapan gagasan boost (step-up). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai boost (step-up) dalam contoh penerapan gagasan boost (step-up)</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: induktor dan kapasitor menyaring riak keluaran konverter. Pembaca dikenalkan pada kosakata pokoknya — boost (step-up) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan boost (step-up), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan boost (step-up) yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan boost (step-up). Ruang subbab sebelumnya ("Penerapan boost (step-up) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan boost (step-up) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada boost (step-up) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian contoh penerapan gagasan boost (step-up). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boost (step-up) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam boost (step-up) dalam contoh penerapan gagasan boost (step-up)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boost (step-up) sebagaimana dirumuskan pakem kelompok Elektronika Daya: PWM mengatur lebar pulsa pada frekuensi tetap. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan boost (step-up). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boost (step-up) diringkas oleh pakem kelompok berikut: konverter buck: Vo = D x Vin lewat duty cycle. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boost (step-up) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boost (step-up) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada boost (step-up), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boost (step-up) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boost (step-up) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan boost (step-up). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan boost (step-up) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar switching frequency". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boost (step-up) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pertanyaan terbuka seputar switching frequency</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian switching frequency dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung switching frequency; Batas keabsahan dan kegagalan model switching frequency; Pertanyaan terbuka terkait switching frequency. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar switching frequency sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian switching frequency dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan switching frequency secara tepat dalam rangkaian pertanyaan terbuka seputar switching frequency. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai switching frequency — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian switching frequency dalam pertanyaan terbuka seputar switching frequency</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah switching frequency, dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — switching frequency — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar switching frequency, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks switching frequency.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada switching frequency, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar switching frequency yang memuat switching frequency: diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada switching frequency baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada switching frequency diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada switching frequency, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar switching frequency. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung switching frequency") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, switching frequency meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar switching frequency. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung switching frequency", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung switching frequency</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan switching frequency secara tepat dalam rangkaian pertanyaan terbuka seputar switching frequency. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai switching frequency — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar switching frequency</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung switching frequency pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: switching frequency dipahami mengikuti pakem kelompok Elektronika Daya — rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Pembaca dikenalkan pada kosakata pokoknya — switching frequency — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar switching frequency, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada switching frequency bertumpu pada pakem kelompok ini: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal switching frequency dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar switching frequency diambil kasus yang memuat switching frequency, lalu switching frequency dikerjakan mengikuti pakem PWM mengatur lebar pulsa pada frekuensi tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data switching frequency dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga switching frequency harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar switching frequency. Ruang subbab sebelumnya ("Pengertian switching frequency dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model switching frequency") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian switching frequency dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, switching frequency kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model switching frequency", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar switching frequency dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model switching frequency</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan switching frequency secara tepat dalam rangkaian pertanyaan terbuka seputar switching frequency. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil switching frequency dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar switching frequency</li>
    <li>Pokok kegagalan model switching frequency pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti switching frequency sebagaimana dirumuskan pakem kelompok Elektronika Daya: PWM mengatur lebar pulsa pada frekuensi tetap. Istilah penyusunnya — switching frequency — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar switching frequency. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur switching frequency diringkas oleh pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi switching frequency pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus switching frequency dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada switching frequency, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data switching frequency yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang switching frequency dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar switching frequency dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung switching frequency") dan subbab berikutnya ("Pertanyaan terbuka terkait switching frequency") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung switching frequency" sebagai bekal masuk; tanpa bekal itu, switching frequency kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait switching frequency", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil switching frequency sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait switching frequency</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan switching frequency secara tepat dalam rangkaian pertanyaan terbuka seputar switching frequency. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai switching frequency — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait switching frequency dalam pertanyaan terbuka seputar switching frequency</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti switching frequency sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — switching frequency — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar switching frequency. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur switching frequency diringkas oleh pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi switching frequency pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus switching frequency dari awal sampai akhir: rumusan soal, penerapan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda pada switching frequency, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data switching frequency yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang switching frequency dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar switching frequency. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model switching frequency") dan subbab berikutnya ("Sejarah singkat pemahaman tentang switching frequency") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model switching frequency" sebagai bekal masuk; tanpa bekal itu, switching frequency kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang switching frequency", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil switching frequency sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang switching frequency</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan switching frequency secara tepat dalam rangkaian pertanyaan terbuka seputar switching frequency. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai switching frequency — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang switching frequency dalam pertanyaan terbuka seputar switching frequency</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah switching frequency, dibaca persis dalam pakem kelompok Elektronika Daya: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Pembaca dikenalkan pada kosakata pokoknya — switching frequency — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar switching frequency, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks switching frequency.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada switching frequency, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar switching frequency yang memuat switching frequency: diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada switching frequency baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada switching frequency diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada switching frequency, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar switching frequency dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait switching frequency") dan subbab berikutnya ("Sintesis sementara mengenai switching frequency") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait switching frequency" sebagai bekal masuk; tanpa bekal itu, switching frequency kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai switching frequency", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem konverter buck: Vo = D x Vin lewat duty cycle dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai switching frequency</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan switching frequency secara tepat dalam rangkaian pertanyaan terbuka seputar switching frequency. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok switching frequency tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai switching frequency dalam pertanyaan terbuka seputar switching frequency</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: switching frequency dipahami mengikuti pakem kelompok Elektronika Daya — penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Unsur istilah yang menyusunnya (switching frequency) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar switching frequency umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada switching frequency bertumpu pada pakem kelompok ini: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal switching frequency dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar switching frequency diambil kasus yang memuat switching frequency, lalu switching frequency dikerjakan mengikuti pakem konverter buck: Vo = D x Vin lewat duty cycle sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data switching frequency dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga switching frequency harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar switching frequency dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang switching frequency") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang switching frequency" sebagai bekal masuk; tanpa bekal itu, switching frequency kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar switching frequency untuk dipakai pada bab berikutnya, "Mekanisme di balik buck (step-down)". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar switching frequency dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Mekanisme di balik buck (step-down)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian buck (step-down) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar buck (step-down); Mekanisme buck (step-down) langkah demi langkah; Salah tafsir yang lazim mengenai buck (step-down). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik buck (step-down) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian buck (step-down) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian mekanisme di balik buck (step-down). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok buck (step-down) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian buck (step-down) dalam mekanisme di balik buck (step-down)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik buck (step-down). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, buck (step-down) meletakkan bekal bagi seluruh rangkaian mekanisme di balik buck (step-down). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian mekanisme di balik buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik buck (step-down)</li>
    <li>Pokok hubungan dasar buck (step-down) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik buck (step-down). Ruang subbab sebelumnya ("Pengertian buck (step-down) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme buck (step-down) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian buck (step-down) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme buck (step-down) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan mekanisme di balik buck (step-down) dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada buck (step-down), kekeliruan khas pembaca adalah tertukar antara buck (step-down) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme buck (step-down) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian mekanisme di balik buck (step-down). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok buck (step-down) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme buck (step-down) langkah demi langkah dalam mekanisme di balik buck (step-down)</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik buck (step-down). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar buck (step-down)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada buck (step-down) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik buck (step-down). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian mekanisme di balik buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai buck (step-down) dalam mekanisme di balik buck (step-down)</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme buck (step-down) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme buck (step-down) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada buck (step-down) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (induktor dan kapasitor menyaring riak keluaran konverter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian mekanisme di balik buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait buck (step-down) dalam mekanisme di balik buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem PWM mengatur lebar pulsa pada frekuensi tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik buck (step-down). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik buck (step-down) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang buck (step-down)". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan mekanisme di balik buck (step-down) dengan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Salah tafsir yang lazim tentang buck (step-down)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui besaran penentu dan hubungan dasar buck (step-down); Bukti, data, dan contoh pendukung buck (step-down); Penerapan buck (step-down) pada kasus nyata; Pertanyaan terbuka terkait buck (step-down). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang buck (step-down) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian salah tafsir yang lazim tentang buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang buck (step-down)</li>
    <li>Pokok hubungan dasar buck (step-down) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, buck (step-down) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang buck (step-down). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem PWM mengatur lebar pulsa pada frekuensi tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada buck (step-down) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang buck (step-down). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian salah tafsir yang lazim tentang buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang buck (step-down)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung buck (step-down) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar buck (step-down)") dan subbab berikutnya ("Penerapan buck (step-down) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan buck (step-down) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan buck (step-down) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian salah tafsir yang lazim tentang buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan buck (step-down) pada kasus nyata dalam salah tafsir yang lazim tentang buck (step-down)</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang buck (step-down). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung buck (step-down)") dan subbab berikutnya ("Pertanyaan terbuka terkait buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada buck (step-down) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang buck (step-down). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem induktor dan kapasitor menyaring riak keluaran konverter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian salah tafsir yang lazim tentang buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait buck (step-down) dalam salah tafsir yang lazim tentang buck (step-down)</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan buck (step-down) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan buck (step-down) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem PWM mengatur lebar pulsa pada frekuensi tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian salah tafsir yang lazim tentang buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan buck (step-down) dalam salah tafsir yang lazim tentang buck (step-down)</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang buck (step-down). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait buck (step-down)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada buck (step-down) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang buck (step-down). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem induktor dan kapasitor menyaring riak keluaran konverter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian salah tafsir yang lazim tentang buck (step-down). Pada akhir subbab, pembaca sanggup membedakan buck (step-down) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang buck (step-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam buck (step-down) dalam salah tafsir yang lazim tentang buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang buck (step-down). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan buck (step-down)") dan subbab berikutnya ("Sintesis sementara mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem induktor dan kapasitor menyaring riak keluaran konverter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian salah tafsir yang lazim tentang buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai buck (step-down) dalam salah tafsir yang lazim tentang buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang buck (step-down). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang buck (step-down) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai boost (step-up)". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Bukti dan data mengenai boost (step-up)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian boost (step-up) dan kedudukannya dalam bab ini; Mekanisme boost (step-up) langkah demi langkah; Penerapan boost (step-up) pada kasus nyata; Batas keabsahan dan kegagalan model boost (step-up). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai boost (step-up) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian boost (step-up) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian bukti dan data mengenai boost (step-up). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boost (step-up) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian boost (step-up) dalam bukti dan data mengenai boost (step-up)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: PWM mengatur lebar pulsa pada frekuensi tetap. Pembaca dikenalkan pada kosakata pokoknya — boost (step-up) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai boost (step-up), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai boost (step-up) yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem induktor dan kapasitor menyaring riak keluaran konverter diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai boost (step-up) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme boost (step-up) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boost (step-up) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai boost (step-up). Ke depan, hasilnya diteruskan ke "Mekanisme boost (step-up) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem konverter buck: Vo = D x Vin lewat duty cycle dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme boost (step-up) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian bukti dan data mengenai boost (step-up). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme boost (step-up) langkah demi langkah dalam bukti dan data mengenai boost (step-up)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boost (step-up) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (boost (step-up)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai boost (step-up) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boost (step-up) diringkas oleh pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boost (step-up) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boost (step-up) dari awal sampai akhir: rumusan soal, penerapan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V pada boost (step-up), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boost (step-up) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boost (step-up) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai boost (step-up) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian boost (step-up) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan boost (step-up) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian boost (step-up) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan boost (step-up) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boost (step-up) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada boost (step-up) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai boost (step-up). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PWM mengatur lebar pulsa pada frekuensi tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan boost (step-up) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian bukti dan data mengenai boost (step-up). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan boost (step-up) pada kasus nyata dalam bukti dan data mengenai boost (step-up)</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boost (step-up) sebagaimana dirumuskan pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Unsur istilah yang menyusunnya (boost (step-up)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai boost (step-up) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boost (step-up) diringkas oleh pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boost (step-up) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boost (step-up) dari awal sampai akhir: rumusan soal, penerapan pakem konverter buck: Vo = D x Vin lewat duty cycle pada boost (step-up), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boost (step-up) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boost (step-up) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai boost (step-up). Ruang subbab sebelumnya ("Mekanisme boost (step-up) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme boost (step-up) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boost (step-up) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada boost (step-up) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai boost (step-up). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian bukti dan data mengenai boost (step-up). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boost (step-up) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai boost (step-up)</li>
    <li>Pokok kegagalan model boost (step-up) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — induktor dan kapasitor menyaring riak keluaran konverter. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai boost (step-up). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai boost (step-up) diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai boost (step-up) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan boost (step-up) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan boost (step-up) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai boost (step-up) dengan pakem PWM mengatur lebar pulsa pada frekuensi tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian bukti dan data mengenai boost (step-up). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boost (step-up) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai boost (step-up) dalam bukti dan data mengenai boost (step-up)</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai boost (step-up). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai boost (step-up) diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem konverter buck: Vo = D x Vin lewat duty cycle sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai boost (step-up). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model boost (step-up)") dan subbab berikutnya ("Pertanyaan terbuka terkait boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai boost (step-up) dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boost (step-up), kekeliruan khas pembaca adalah tertukar antara boost (step-up) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian bukti dan data mengenai boost (step-up). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boost (step-up) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait boost (step-up) dalam bukti dan data mengenai boost (step-up)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai boost (step-up). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai boost (step-up) yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem induktor dan kapasitor menyaring riak keluaran konverter diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai boost (step-up). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai boost (step-up)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem konverter buck: Vo = D x Vin lewat duty cycle dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian bukti dan data mengenai boost (step-up). Pada akhir subbab, pembaca sanggup membedakan boost (step-up) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai boost (step-up).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang boost (step-up) dalam bukti dan data mengenai boost (step-up)</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai boost (step-up). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai boost (step-up) yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem konverter buck: Vo = D x Vin lewat duty cycle diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai boost (step-up). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai boost (step-up) untuk dipakai pada bab berikutnya, "Mekanisme di balik IC controllers (LM2576, MP1584)". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme di balik IC controllers (LM2576, MP1584)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584); Penerapan IC controllers (LM2576, MP1584) pada kasus nyata; Salah tafsir yang lazim mengenai IC controllers (LM2576, MP1584). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik IC controllers (LM2576, MP1584) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Pada akhir subbab, pembaca sanggup membedakan IC controllers (LM2576 dari MP1584) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik IC controllers (LM2576, MP1584).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IC controllers (LM2576 dalam mekanisme di balik IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — PWM mengatur lebar pulsa pada frekuensi tetap. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik IC controllers (LM2576, MP1584). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IC controllers (LM2576, MP1584) meletakkan bekal bagi seluruh rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan mekanisme di balik IC controllers (LM2576, MP1584) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IC controllers (LM2576 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik IC controllers (LM2576, MP1584)</li>
    <li>Pokok hubungan dasar IC controllers (LM2576 pada subbab ini</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: PWM mengatur lebar pulsa pada frekuensi tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik IC controllers (LM2576, MP1584) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan IC controllers (LM2576, MP1584) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian IC controllers (LM2576, MP1584) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan IC controllers (LM2576, MP1584) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan mekanisme di balik IC controllers (LM2576, MP1584) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IC controllers (LM2576, MP1584), kekeliruan khas pembaca adalah tertukar antara IC controllers (LM2576 dan MP1584), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan IC controllers (LM2576, MP1584) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Pada akhir subbab, pembaca sanggup membedakan IC controllers (LM2576 dari MP1584) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik IC controllers (LM2576, MP1584).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IC controllers (LM2576 dalam mekanisme di balik IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IC controllers (LM2576, MP1584), dibaca persis dalam pakem kelompok Elektronika Daya: PWM mengatur lebar pulsa pada frekuensi tetap. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IC controllers (LM2576, MP1584).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IC controllers (LM2576, MP1584), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik IC controllers (LM2576, MP1584) yang memuat IC controllers (LM2576: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter buck: Vo = D x Vin lewat duty cycle diterapkan pada IC controllers (LM2576, MP1584) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IC controllers (LM2576 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IC controllers (LM2576, MP1584), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IC controllers (LM2576, MP1584) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IC controllers (LM2576 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai IC controllers (LM2576 dalam mekanisme di balik IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Pembaca dikenalkan pada kosakata pokoknya — IC controllers (LM2576; MP1584) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik IC controllers (LM2576, MP1584), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Penerapan IC controllers (LM2576, MP1584) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IC controllers (LM2576, MP1584) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan mekanisme di balik IC controllers (LM2576, MP1584) dengan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IC controllers (LM2576, MP1584), kekeliruan khas pembaca adalah tertukar antara IC controllers (LM2576 dan MP1584), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IC controllers (LM2576 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IC controllers (LM2576 dalam mekanisme di balik IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IC controllers (LM2576, MP1584) sebagaimana dirumuskan pakem kelompok Elektronika Daya: PWM mengatur lebar pulsa pada frekuensi tetap. Unsur istilah yang menyusunnya (IC controllers (LM2576; MP1584)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik IC controllers (LM2576, MP1584) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IC controllers (LM2576, MP1584) diringkas oleh pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IC controllers (LM2576, MP1584) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IC controllers (LM2576 dari awal sampai akhir: rumusan soal, penerapan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda pada IC controllers (LM2576, MP1584), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IC controllers (LM2576 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IC controllers (LM2576, MP1584) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IC controllers (LM2576, MP1584) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IC controllers (LM2576 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IC controllers (LM2576 dalam mekanisme di balik IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IC controllers (LM2576, MP1584) sebagaimana dirumuskan pakem kelompok Elektronika Daya: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Unsur istilah yang menyusunnya (IC controllers (LM2576; MP1584)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik IC controllers (LM2576, MP1584) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IC controllers (LM2576, MP1584) diringkas oleh pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IC controllers (LM2576, MP1584) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IC controllers (LM2576 dari awal sampai akhir: rumusan soal, penerapan pakem induktor dan kapasitor menyaring riak keluaran konverter pada IC controllers (LM2576, MP1584), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IC controllers (LM2576 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IC controllers (LM2576, MP1584) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Sintesis sementara mengenai IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IC controllers (LM2576, MP1584) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada IC controllers (LM2576, MP1584) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik IC controllers (LM2576, MP1584). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PWM mengatur lebar pulsa pada frekuensi tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian mekanisme di balik IC controllers (LM2576, MP1584). Pada akhir subbab, pembaca sanggup membedakan IC controllers (LM2576 dari MP1584) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik IC controllers (LM2576, MP1584).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IC controllers (LM2576 dalam mekanisme di balik IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — PWM mengatur lebar pulsa pada frekuensi tetap. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik IC controllers (LM2576, MP1584) untuk dipakai pada bab berikutnya, "Keterkaitan boost (step-up) dengan bahasan lain di buku ini". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan mekanisme di balik IC controllers (LM2576, MP1584) dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Keterkaitan boost (step-up) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui penerapan boost (step-up) pada kasus nyata; Salah tafsir yang lazim mengenai boost (step-up); Pertanyaan terbuka terkait boost (step-up); Teknik pengukuran yang terkait dengan boost (step-up). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan boost (step-up) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan boost (step-up) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian keterkaitan boost (step-up) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan boost (step-up) pada kasus nyata dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan boost (step-up) dengan bahasan lain di buku ini yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boost (step-up) meletakkan bekal bagi seluruh rangkaian keterkaitan boost (step-up) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem induktor dan kapasitor menyaring riak keluaran konverter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada boost (step-up) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penyearah sinkron MOSFET mengurangi rugi konduksi dioda); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian keterkaitan boost (step-up) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai boost (step-up) dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — induktor dan kapasitor menyaring riak keluaran konverter. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan boost (step-up) dengan bahasan lain di buku ini diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan boost (step-up) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan boost (step-up) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan boost (step-up) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan boost (step-up) dengan bahasan lain di buku ini dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boost (step-up), kekeliruan khas pembaca adalah tertukar antara boost (step-up) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian keterkaitan boost (step-up) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait boost (step-up) dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boost (step-up) sebagaimana dirumuskan pakem kelompok Elektronika Daya: PWM mengatur lebar pulsa pada frekuensi tetap. Pembaca dikenalkan pada kosakata pokoknya — boost (step-up) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan boost (step-up) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boost (step-up) diringkas oleh pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boost (step-up) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boost (step-up) dari awal sampai akhir: rumusan soal, penerapan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET pada boost (step-up), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boost (step-up) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boost (step-up) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan boost (step-up) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai boost (step-up)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boost (step-up) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian keterkaitan boost (step-up) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan boost (step-up) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan boost (step-up) dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan boost (step-up) dengan bahasan lain di buku ini yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem induktor dan kapasitor menyaring riak keluaran konverter diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait boost (step-up)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada boost (step-up) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PWM mengatur lebar pulsa pada frekuensi tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian keterkaitan boost (step-up) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan boost (step-up) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam boost (step-up) dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Pembaca dikenalkan pada kosakata pokoknya — boost (step-up) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan boost (step-up) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan boost (step-up) dengan bahasan lain di buku ini yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan boost (step-up) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan boost (step-up) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar buck-boost (inverter)". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pertanyaan terbuka seputar buck-boost (inverter)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui bukti, data, dan contoh pendukung buck-boost (inverter); Penerapan buck-boost (inverter) pada kasus nyata; Pertanyaan terbuka terkait buck-boost (inverter); Teknik pengukuran yang terkait dengan buck-boost (inverter). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar buck-boost (inverter) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian pertanyaan terbuka seputar buck-boost (inverter). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck-boost (inverter) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar buck-boost (inverter)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung buck-boost (inverter) pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck-boost (inverter) dipahami mengikuti pakem kelompok Elektronika Daya — penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Pembaca dikenalkan pada kosakata pokoknya — buck-boost (inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar buck-boost (inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck-boost (inverter) bertumpu pada pakem kelompok ini: konverter buck: Vo = D x Vin lewat duty cycle. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck-boost (inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar buck-boost (inverter) diambil kasus yang memuat buck-boost (inverter), lalu buck-boost (inverter) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck-boost (inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck-boost (inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar buck-boost (inverter). Ruang subbab berikutnya ("Penerapan buck-boost (inverter) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, buck-boost (inverter) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar buck-boost (inverter). Ke depan, hasilnya diteruskan ke "Penerapan buck-boost (inverter) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar buck-boost (inverter) dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan buck-boost (inverter) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian pertanyaan terbuka seputar buck-boost (inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok buck-boost (inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan buck-boost (inverter) pada kasus nyata dalam pertanyaan terbuka seputar buck-boost (inverter)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck-boost (inverter) dipahami mengikuti pakem kelompok Elektronika Daya — induktor dan kapasitor menyaring riak keluaran konverter. Pembaca dikenalkan pada kosakata pokoknya — buck-boost (inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar buck-boost (inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck-boost (inverter) bertumpu pada pakem kelompok ini: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck-boost (inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar buck-boost (inverter) diambil kasus yang memuat buck-boost (inverter), lalu buck-boost (inverter) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck-boost (inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck-boost (inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar buck-boost (inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung buck-boost (inverter)") dan subbab berikutnya ("Pertanyaan terbuka terkait buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung buck-boost (inverter)" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait buck-boost (inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar buck-boost (inverter) dengan pakem PWM mengatur lebar pulsa pada frekuensi tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada buck-boost (inverter), kekeliruan khas pembaca adalah tertukar antara buck-boost (inverter) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian pertanyaan terbuka seputar buck-boost (inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck-boost (inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait buck-boost (inverter) dalam pertanyaan terbuka seputar buck-boost (inverter)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck-boost (inverter) sebagaimana dirumuskan pakem kelompok Elektronika Daya: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Unsur istilah yang menyusunnya (buck-boost (inverter)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar buck-boost (inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck-boost (inverter) diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck-boost (inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck-boost (inverter) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada buck-boost (inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck-boost (inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck-boost (inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar buck-boost (inverter). Ruang subbab sebelumnya ("Penerapan buck-boost (inverter) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan buck-boost (inverter) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan buck-boost (inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem konverter buck: Vo = D x Vin lewat duty cycle; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck-boost (inverter) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian pertanyaan terbuka seputar buck-boost (inverter). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck-boost (inverter) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan buck-boost (inverter) dalam pertanyaan terbuka seputar buck-boost (inverter)</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck-boost (inverter), dibaca persis dalam pakem kelompok Elektronika Daya: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Unsur istilah yang menyusunnya (buck-boost (inverter)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar buck-boost (inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck-boost (inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck-boost (inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar buck-boost (inverter) yang memuat buck-boost (inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem konverter buck: Vo = D x Vin lewat duty cycle diterapkan pada buck-boost (inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck-boost (inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck-boost (inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar buck-boost (inverter). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait buck-boost (inverter)") dan subbab berikutnya ("Sintesis sementara mengenai buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait buck-boost (inverter)" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai buck-boost (inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem PWM mengatur lebar pulsa pada frekuensi tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada buck-boost (inverter) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian pertanyaan terbuka seputar buck-boost (inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck-boost (inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai buck-boost (inverter) dalam pertanyaan terbuka seputar buck-boost (inverter)</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck-boost (inverter) sebagaimana dirumuskan pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Pembaca dikenalkan pada kosakata pokoknya — buck-boost (inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar buck-boost (inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck-boost (inverter) diringkas oleh pakem kelompok berikut: konverter buck: Vo = D x Vin lewat duty cycle. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck-boost (inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck-boost (inverter) dari awal sampai akhir: rumusan soal, penerapan pakem induktor dan kapasitor menyaring riak keluaran konverter pada buck-boost (inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck-boost (inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck-boost (inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar buck-boost (inverter). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan buck-boost (inverter)" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar buck-boost (inverter) untuk dipakai pada bab berikutnya, "Teknik analisis terkait buck-boost (inverter)". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck-boost (inverter) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Teknik analisis terkait buck-boost (inverter)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui besaran penentu dan hubungan dasar buck-boost (inverter); Mekanisme buck-boost (inverter) langkah demi langkah; Bukti, data, dan contoh pendukung buck-boost (inverter); Batas keabsahan dan kegagalan model buck-boost (inverter). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait buck-boost (inverter) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian teknik analisis terkait buck-boost (inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck-boost (inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait buck-boost (inverter)</li>
    <li>Pokok hubungan dasar buck-boost (inverter) pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck-boost (inverter) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck-boost (inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck-boost (inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck-boost (inverter) bertumpu pada pakem kelompok ini: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck-boost (inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait buck-boost (inverter) diambil kasus yang memuat buck-boost (inverter), lalu buck-boost (inverter) dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck-boost (inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck-boost (inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait buck-boost (inverter). Ruang subbab berikutnya ("Mekanisme buck-boost (inverter) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, buck-boost (inverter) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait buck-boost (inverter). Ke depan, hasilnya diteruskan ke "Mekanisme buck-boost (inverter) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait buck-boost (inverter) dengan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada buck-boost (inverter), kekeliruan khas pembaca adalah tertukar antara buck-boost (inverter) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme buck-boost (inverter) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian teknik analisis terkait buck-boost (inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck-boost (inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme buck-boost (inverter) langkah demi langkah dalam teknik analisis terkait buck-boost (inverter)</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck-boost (inverter), dibaca persis dalam pakem kelompok Elektronika Daya: induktor dan kapasitor menyaring riak keluaran konverter. Unsur istilah yang menyusunnya (buck-boost (inverter)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait buck-boost (inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck-boost (inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck-boost (inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait buck-boost (inverter) yang memuat buck-boost (inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V diterapkan pada buck-boost (inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck-boost (inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck-boost (inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait buck-boost (inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar buck-boost (inverter)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar buck-boost (inverter)" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung buck-boost (inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada buck-boost (inverter) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penyearah sinkron MOSFET mengurangi rugi konduksi dioda); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian teknik analisis terkait buck-boost (inverter). Pada akhir subbab, pembaca sanggup membedakan buck-boost (inverter) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait buck-boost (inverter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait buck-boost (inverter)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung buck-boost (inverter) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck-boost (inverter) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck-boost (inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck-boost (inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck-boost (inverter) bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck-boost (inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait buck-boost (inverter) diambil kasus yang memuat buck-boost (inverter), lalu buck-boost (inverter) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck-boost (inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck-boost (inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait buck-boost (inverter). Ruang subbab sebelumnya ("Mekanisme buck-boost (inverter) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme buck-boost (inverter) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model buck-boost (inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait buck-boost (inverter) dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian teknik analisis terkait buck-boost (inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok buck-boost (inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait buck-boost (inverter)</li>
    <li>Pokok kegagalan model buck-boost (inverter) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck-boost (inverter) dipahami mengikuti pakem kelompok Elektronika Daya — penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Pembaca dikenalkan pada kosakata pokoknya — buck-boost (inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck-boost (inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck-boost (inverter) bertumpu pada pakem kelompok ini: konverter buck: Vo = D x Vin lewat duty cycle. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck-boost (inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait buck-boost (inverter) diambil kasus yang memuat buck-boost (inverter), lalu buck-boost (inverter) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck-boost (inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck-boost (inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait buck-boost (inverter). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung buck-boost (inverter)") dan subbab berikutnya ("Pertanyaan terbuka terkait buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung buck-boost (inverter)" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait buck-boost (inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait buck-boost (inverter) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian teknik analisis terkait buck-boost (inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck-boost (inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait buck-boost (inverter) dalam teknik analisis terkait buck-boost (inverter)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck-boost (inverter) dipahami mengikuti pakem kelompok Elektronika Daya — PWM mengatur lebar pulsa pada frekuensi tetap. Pembaca dikenalkan pada kosakata pokoknya — buck-boost (inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck-boost (inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck-boost (inverter) bertumpu pada pakem kelompok ini: konverter buck: Vo = D x Vin lewat duty cycle. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck-boost (inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait buck-boost (inverter) diambil kasus yang memuat buck-boost (inverter), lalu buck-boost (inverter) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck-boost (inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck-boost (inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait buck-boost (inverter). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model buck-boost (inverter)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model buck-boost (inverter)" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam buck-boost (inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait buck-boost (inverter) dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam buck-boost (inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck-boost (inverter) secara tepat dalam rangkaian teknik analisis terkait buck-boost (inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck-boost (inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam buck-boost (inverter) dalam teknik analisis terkait buck-boost (inverter)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck-boost (inverter), dibaca persis dalam pakem kelompok Elektronika Daya: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Istilah penyusunnya — buck-boost (inverter) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait buck-boost (inverter). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konverter buck: Vo = D x Vin lewat duty cycle. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck-boost (inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck-boost (inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait buck-boost (inverter) yang memuat buck-boost (inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem induktor dan kapasitor menyaring riak keluaran konverter diterapkan pada buck-boost (inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck-boost (inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck-boost (inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait buck-boost (inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait buck-boost (inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait buck-boost (inverter)" sebagai bekal masuk; tanpa bekal itu, buck-boost (inverter) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait buck-boost (inverter) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang buck (step-down)". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Sejarah perkembangan pemahaman tentang buck (step-down)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian buck (step-down) dan kedudukannya dalam bab ini; Penerapan buck (step-down) pada kasus nyata; Salah tafsir yang lazim mengenai buck (step-down); Sejarah singkat pemahaman tentang buck (step-down). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang buck (step-down) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian buck (step-down) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian buck (step-down) dalam sejarah perkembangan pemahaman tentang buck (step-down)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang buck (step-down). Ruang subbab berikutnya ("Penerapan buck (step-down) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, buck (step-down) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang buck (step-down). Ke depan, hasilnya diteruskan ke "Penerapan buck (step-down) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan buck (step-down) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang buck (step-down). Pada akhir subbab, pembaca sanggup membedakan buck (step-down) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang buck (step-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan buck (step-down) pada kasus nyata dalam sejarah perkembangan pemahaman tentang buck (step-down)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang buck (step-down). Ruang subbab sebelumnya ("Pengertian buck (step-down) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian buck (step-down) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada buck (step-down) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang buck (step-down). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PWM mengatur lebar pulsa pada frekuensi tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai buck (step-down) dalam sejarah perkembangan pemahaman tentang buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang buck (step-down). Ruang subbab sebelumnya ("Penerapan buck (step-down) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan buck (step-down) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem induktor dan kapasitor menyaring riak keluaran konverter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada buck (step-down) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang buck (step-down). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang buck (step-down). Pada akhir subbab, pembaca sanggup membedakan buck (step-down) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang buck (step-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang buck (step-down) dalam sejarah perkembangan pemahaman tentang buck (step-down)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang buck (step-down). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai buck (step-down)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam buck (step-down) dalam sejarah perkembangan pemahaman tentang buck (step-down)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang buck (step-down). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang buck (step-down)") dan subbab berikutnya ("Sintesis sementara mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang buck (step-down) dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang buck (step-down). Pada akhir subbab, pembaca sanggup membedakan buck (step-down) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang buck (step-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai buck (step-down) dalam sejarah perkembangan pemahaman tentang buck (step-down)</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem induktor dan kapasitor menyaring riak keluaran konverter pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang buck (step-down). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang buck (step-down) untuk dipakai pada bab berikutnya, "Teknik analisis terkait buck (step-down)". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem PWM mengatur lebar pulsa pada frekuensi tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teknik analisis terkait buck (step-down)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui mekanisme buck (step-down) langkah demi langkah; Bukti, data, dan contoh pendukung buck (step-down); Batas keabsahan dan kegagalan model buck (step-down); Sejarah singkat pemahaman tentang buck (step-down). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait buck (step-down) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme buck (step-down) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian teknik analisis terkait buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme buck (step-down) langkah demi langkah dalam teknik analisis terkait buck (step-down)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem PWM mengatur lebar pulsa pada frekuensi tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait buck (step-down). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, buck (step-down) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait buck (step-down). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait buck (step-down) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada buck (step-down), kekeliruan khas pembaca adalah tertukar antara buck (step-down) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian teknik analisis terkait buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait buck (step-down)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung buck (step-down) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem PWM mengatur lebar pulsa pada frekuensi tetap pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait buck (step-down). Ruang subbab sebelumnya ("Mekanisme buck (step-down) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme buck (step-down) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian teknik analisis terkait buck (step-down). Pada akhir subbab, pembaca sanggup membedakan buck (step-down) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait buck (step-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait buck (step-down)</li>
    <li>Pokok kegagalan model buck (step-down) pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti buck (step-down) sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur buck (step-down) diringkas oleh pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi buck (step-down) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus buck (step-down) dari awal sampai akhir: rumusan soal, penerapan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus pada buck (step-down), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data buck (step-down) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang buck (step-down) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait buck (step-down). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung buck (step-down)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil buck (step-down) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian teknik analisis terkait buck (step-down). Pada akhir subbab, pembaca sanggup membedakan buck (step-down) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait buck (step-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang buck (step-down) dalam teknik analisis terkait buck (step-down)</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — buck (step-down) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait buck (step-down). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait buck (step-down) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model buck (step-down)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian teknik analisis terkait buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan buck (step-down) dalam teknik analisis terkait buck (step-down)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah buck (step-down), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks buck (step-down).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada buck (step-down), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait buck (step-down) yang memuat buck (step-down): diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada buck (step-down) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada buck (step-down) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada buck (step-down), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait buck (step-down). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang buck (step-down)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada buck (step-down) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (induktor dan kapasitor menyaring riak keluaran konverter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian teknik analisis terkait buck (step-down). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai buck (step-down) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam buck (step-down) dalam teknik analisis terkait buck (step-down)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Pembaca dikenalkan pada kosakata pokoknya — buck (step-down) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait buck (step-down), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: PWM mengatur lebar pulsa pada frekuensi tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem induktor dan kapasitor menyaring riak keluaran konverter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait buck (step-down). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan buck (step-down)") dan subbab berikutnya ("Sintesis sementara mengenai buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai buck (step-down)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait buck (step-down) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai buck (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan buck (step-down) secara tepat dalam rangkaian teknik analisis terkait buck (step-down). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil buck (step-down) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai buck (step-down) dalam teknik analisis terkait buck (step-down)</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: buck (step-down) dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (buck (step-down)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait buck (step-down) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada buck (step-down) bertumpu pada pakem kelompok ini: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal buck (step-down) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait buck (step-down) diambil kasus yang memuat buck (step-down), lalu buck (step-down) dikerjakan mengikuti pakem PWM mengatur lebar pulsa pada frekuensi tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data buck (step-down) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga buck (step-down) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait buck (step-down). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam buck (step-down)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam buck (step-down)" sebagai bekal masuk; tanpa bekal itu, buck (step-down) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait buck (step-down) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait buck (step-down) dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584); Bukti, data, dan contoh pendukung IC controllers (LM2576, MP1584); Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584); Sejarah singkat pemahaman tentang IC controllers (LM2576, MP1584). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IC controllers (LM2576 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)</li>
    <li>Pokok hubungan dasar IC controllers (LM2576 pada subbab ini</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IC controllers (LM2576, MP1584), dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IC controllers (LM2576, MP1584).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IC controllers (LM2576, MP1584), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) yang memuat IC controllers (LM2576: diketahui dan ditanyakan ditulis lebih dulu, pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET diterapkan pada IC controllers (LM2576, MP1584) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IC controllers (LM2576 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IC controllers (LM2576, MP1584), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IC controllers (LM2576, MP1584) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IC controllers (LM2576, MP1584) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Pada akhir subbab, pembaca sanggup membedakan IC controllers (LM2576 dari MP1584) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IC controllers (LM2576 pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IC controllers (LM2576, MP1584), dibaca persis dalam pakem kelompok Elektronika Daya: induktor dan kapasitor menyaring riak keluaran konverter. Unsur istilah yang menyusunnya (IC controllers (LM2576; MP1584)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IC controllers (LM2576, MP1584).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IC controllers (LM2576, MP1584), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) yang memuat IC controllers (LM2576: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter buck: Vo = D x Vin lewat duty cycle diterapkan pada IC controllers (LM2576, MP1584) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IC controllers (LM2576 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IC controllers (LM2576, MP1584), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IC controllers (LM2576 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)</li>
    <li>Pokok kegagalan model IC controllers (LM2576 pada subbab ini</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — PWM mengatur lebar pulsa pada frekuensi tetap. Pembaca dikenalkan pada kosakata pokoknya — IC controllers (LM2576; MP1584) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: konverter buck: Vo = D x Vin lewat duty cycle. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IC controllers (LM2576 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IC controllers (LM2576 dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IC controllers (LM2576, MP1584) dipahami mengikuti pakem kelompok Elektronika Daya — penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Unsur istilah yang menyusunnya (IC controllers (LM2576; MP1584)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IC controllers (LM2576, MP1584) bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IC controllers (LM2576, MP1584) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) diambil kasus yang memuat IC controllers (LM2576, lalu IC controllers (LM2576, MP1584) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IC controllers (LM2576 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IC controllers (LM2576, MP1584) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IC controllers (LM2576 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IC controllers (LM2576 dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IC controllers (LM2576, MP1584), dibaca persis dalam pakem kelompok Elektronika Daya: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IC controllers (LM2576, MP1584).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IC controllers (LM2576, MP1584), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) yang memuat IC controllers (LM2576: diketahui dan ditanyakan ditulis lebih dulu, pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus diterapkan pada IC controllers (LM2576, MP1584) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IC controllers (LM2576 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IC controllers (LM2576, MP1584), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang IC controllers (LM2576, MP1584)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem induktor dan kapasitor menyaring riak keluaran konverter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IC controllers (LM2576, MP1584) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam IC controllers (LM2576, MP1584)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IC controllers (LM2576, MP1584) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Pada akhir subbab, pembaca sanggup membedakan IC controllers (LM2576 dari MP1584) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam IC controllers (LM2576 dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584)</li>
    <li>Pokok MP1584) pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IC controllers (LM2576, MP1584) sebagaimana dirumuskan pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Istilah penyusunnya — IC controllers (LM2576; MP1584) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IC controllers (LM2576, MP1584) diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IC controllers (LM2576, MP1584) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IC controllers (LM2576 dari awal sampai akhir: rumusan soal, penerapan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V pada IC controllers (LM2576, MP1584), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IC controllers (LM2576 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IC controllers (LM2576, MP1584) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan IC controllers (LM2576, MP1584)" sebagai bekal masuk; tanpa bekal itu, IC controllers (LM2576, MP1584) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami IC controllers (LM2576, MP1584) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang boost (step-up)". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem PWM mengatur lebar pulsa pada frekuensi tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IC controllers (LM2576, MP1584) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas keabsahan uraian tentang boost (step-up)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian boost (step-up) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar boost (step-up); Batas keabsahan dan kegagalan model boost (step-up); Pertanyaan terbuka terkait boost (step-up). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang boost (step-up) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian boost (step-up) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian batas keabsahan uraian tentang boost (step-up). Pada akhir subbab, pembaca sanggup membedakan boost (step-up) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang boost (step-up).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian boost (step-up) dalam batas keabsahan uraian tentang boost (step-up)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Unsur istilah yang menyusunnya (boost (step-up)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang boost (step-up) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang boost (step-up) yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem konverter buck: Vo = D x Vin lewat duty cycle diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang boost (step-up). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boost (step-up) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang boost (step-up). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem induktor dan kapasitor menyaring riak keluaran konverter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian batas keabsahan uraian tentang boost (step-up). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boost (step-up) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang boost (step-up)</li>
    <li>Pokok hubungan dasar boost (step-up) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Pembaca dikenalkan pada kosakata pokoknya — boost (step-up) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang boost (step-up), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang boost (step-up) diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang boost (step-up). Ruang subbab sebelumnya ("Pengertian boost (step-up) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian boost (step-up) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang boost (step-up) dengan pakem PWM mengatur lebar pulsa pada frekuensi tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boost (step-up), kekeliruan khas pembaca adalah tertukar antara boost (step-up) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian batas keabsahan uraian tentang boost (step-up). Pada akhir subbab, pembaca sanggup membedakan boost (step-up) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang boost (step-up).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang boost (step-up)</li>
    <li>Pokok kegagalan model boost (step-up) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Istilah penyusunnya — boost (step-up) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang boost (step-up). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: konverter buck: Vo = D x Vin lewat duty cycle. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang boost (step-up) diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem induktor dan kapasitor menyaring riak keluaran konverter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang boost (step-up). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar boost (step-up)") dan subbab berikutnya ("Pertanyaan terbuka terkait boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang boost (step-up) dengan pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian batas keabsahan uraian tentang boost (step-up). Pada akhir subbab, pembaca sanggup membedakan boost (step-up) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang boost (step-up).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait boost (step-up) dalam batas keabsahan uraian tentang boost (step-up)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boost (step-up) dipahami mengikuti pakem kelompok Elektronika Daya — penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Unsur istilah yang menyusunnya (boost (step-up)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang boost (step-up) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boost (step-up) bertumpu pada pakem kelompok ini: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boost (step-up) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang boost (step-up) diambil kasus yang memuat boost (step-up), lalu boost (step-up) dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boost (step-up) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boost (step-up) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang boost (step-up). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model boost (step-up)") dan subbab berikutnya ("Sintesis sementara mengenai boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai boost (step-up)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang boost (step-up) dengan pakem konverter buck: Vo = D x Vin lewat duty cycle; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai boost (step-up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boost (step-up) secara tepat dalam rangkaian batas keabsahan uraian tentang boost (step-up). Pada akhir subbab, pembaca sanggup membedakan boost (step-up) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang boost (step-up).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai boost (step-up) dalam batas keabsahan uraian tentang boost (step-up)</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boost (step-up), dibaca persis dalam pakem kelompok Elektronika Daya: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Pembaca dikenalkan pada kosakata pokoknya — boost (step-up) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang boost (step-up), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PWM mengatur lebar pulsa pada frekuensi tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boost (step-up).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boost (step-up), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang boost (step-up) yang memuat boost (step-up): diketahui dan ditanyakan ditulis lebih dulu, pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda diterapkan pada boost (step-up) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boost (step-up) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boost (step-up), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang boost (step-up). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait boost (step-up)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait boost (step-up)" sebagai bekal masuk; tanpa bekal itu, boost (step-up) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang boost (step-up) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai inductor sizing". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem konverter buck: Vo = D x Vin lewat duty cycle dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Bukti dan data mengenai inductor sizing</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian inductor sizing dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar inductor sizing; Penerapan inductor sizing pada kasus nyata; Batas keabsahan dan kegagalan model inductor sizing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai inductor sizing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian inductor sizing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian bukti dan data mengenai inductor sizing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok inductor sizing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian inductor sizing dalam bukti dan data mengenai inductor sizing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah inductor sizing, dibaca persis dalam pakem kelompok Elektronika Daya: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Istilah penyusunnya — inductor sizing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai inductor sizing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks inductor sizing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada inductor sizing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai inductor sizing yang memuat inductor sizing: diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada inductor sizing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada inductor sizing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada inductor sizing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai inductor sizing. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, inductor sizing meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai inductor sizing. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian bukti dan data mengenai inductor sizing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai inductor sizing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai inductor sizing</li>
    <li>Pokok hubungan dasar inductor sizing pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti inductor sizing sebagaimana dirumuskan pakem kelompok Elektronika Daya: PWM mengatur lebar pulsa pada frekuensi tetap. Istilah penyusunnya — inductor sizing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai inductor sizing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur inductor sizing diringkas oleh pakem kelompok berikut: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi inductor sizing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus inductor sizing dari awal sampai akhir: rumusan soal, penerapan pakem konverter buck: Vo = D x Vin lewat duty cycle pada inductor sizing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data inductor sizing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang inductor sizing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai inductor sizing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian inductor sizing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan inductor sizing pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian inductor sizing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan inductor sizing pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil inductor sizing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada inductor sizing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai inductor sizing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan inductor sizing pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian bukti dan data mengenai inductor sizing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil inductor sizing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan inductor sizing pada kasus nyata dalam bukti dan data mengenai inductor sizing</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: inductor sizing dipahami mengikuti pakem kelompok Elektronika Daya — driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Unsur istilah yang menyusunnya (inductor sizing) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai inductor sizing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada inductor sizing bertumpu pada pakem kelompok ini: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal inductor sizing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai inductor sizing diambil kasus yang memuat inductor sizing, lalu inductor sizing dikerjakan mengikuti pakem konverter buck: Vo = D x Vin lewat duty cycle sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data inductor sizing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga inductor sizing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai inductor sizing. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar inductor sizing") dan subbab berikutnya ("Batas keabsahan dan kegagalan model inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar inductor sizing" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai inductor sizing dengan pakem induktor dan kapasitor menyaring riak keluaran konverter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada inductor sizing, kekeliruan khas pembaca adalah tertukar antara inductor sizing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian bukti dan data mengenai inductor sizing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil inductor sizing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai inductor sizing</li>
    <li>Pokok kegagalan model inductor sizing pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti inductor sizing sebagaimana dirumuskan pakem kelompok Elektronika Daya: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V. Pembaca dikenalkan pada kosakata pokoknya — inductor sizing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai inductor sizing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur inductor sizing diringkas oleh pakem kelompok berikut: penyearah sinkron MOSFET mengurangi rugi konduksi dioda. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi inductor sizing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus inductor sizing dari awal sampai akhir: rumusan soal, penerapan pakem konverter buck: Vo = D x Vin lewat duty cycle pada inductor sizing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data inductor sizing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang inductor sizing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai inductor sizing. Ruang subbab sebelumnya ("Penerapan inductor sizing pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan inductor sizing pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil inductor sizing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian bukti dan data mengenai inductor sizing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok inductor sizing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai inductor sizing dalam bukti dan data mengenai inductor sizing</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: inductor sizing dipahami mengikuti pakem kelompok Elektronika Daya — IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Unsur istilah yang menyusunnya (inductor sizing) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai inductor sizing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada inductor sizing bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal inductor sizing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai inductor sizing diambil kasus yang memuat inductor sizing, lalu inductor sizing dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data inductor sizing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga inductor sizing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai inductor sizing. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model inductor sizing") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model inductor sizing" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai inductor sizing dengan pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada inductor sizing, kekeliruan khas pembaca adalah tertukar antara inductor sizing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian bukti dan data mengenai inductor sizing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai inductor sizing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan inductor sizing dalam bukti dan data mengenai inductor sizing</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah inductor sizing, dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — inductor sizing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai inductor sizing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks inductor sizing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada inductor sizing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai inductor sizing yang memuat inductor sizing: diketahui dan ditanyakan ditulis lebih dulu, pakem PWM mengatur lebar pulsa pada frekuensi tetap diterapkan pada inductor sizing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada inductor sizing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada inductor sizing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai inductor sizing. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai inductor sizing") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai inductor sizing" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam inductor sizing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada inductor sizing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam inductor sizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan inductor sizing secara tepat dalam rangkaian bukti dan data mengenai inductor sizing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok inductor sizing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam inductor sizing dalam bukti dan data mengenai inductor sizing</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: inductor sizing dipahami mengikuti pakem kelompok Elektronika Daya — PWM mengatur lebar pulsa pada frekuensi tetap. Unsur istilah yang menyusunnya (inductor sizing) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai inductor sizing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada inductor sizing bertumpu pada pakem kelompok ini: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal inductor sizing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai inductor sizing diambil kasus yang memuat inductor sizing, lalu inductor sizing dikerjakan mengikuti pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data inductor sizing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga inductor sizing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai inductor sizing. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan inductor sizing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan inductor sizing" sebagai bekal masuk; tanpa bekal itu, inductor sizing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai inductor sizing untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai inductor sizing dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Konverter DC-DC: Buck, Boost, dan Buck-Boost" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost dengan pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem penyearah sinkron MOSFET mengurangi rugi konduksi dioda diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (induktor dan kapasitor menyaring riak keluaran konverter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost dengan pakem PWM mengatur lebar pulsa pada frekuensi tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Elektronika Daya — konverter buck: Vo = D x Vin lewat duty cycle. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: induktor dan kapasitor menyaring riak keluaran konverter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost dengan pakem PWM mengatur lebar pulsa pada frekuensi tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Daya: konverter buck: Vo = D x Vin lewat duty cycle. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: induktor dan kapasitor menyaring riak keluaran konverter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: konverter DC-DC: Buck, Boost, dan Buck-Boost. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Elektronika Daya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (induktor dan kapasitor menyaring riak keluaran konverter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>
