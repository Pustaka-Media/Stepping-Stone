<h1>Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</h1>

<h2>Daftar Bab Buku 69</h2>

<p><strong>Batas Cakupan:</strong> Konsep sistem kendali: loop terbuka versus loop tertutup; umpan balik negatif dan efeknya (pelemahan gangguan, sensitivitas, stabilitas); elemen sistem kendali (plant, sensor, controller, actuator, summing junction); diagram blok dan reductions; signal-flow graph pengantar (aturan Mason sekilas); jenis aksi kendali (on-off, regulator kontinu); contoh loop industri (level tangki, suhu oven, kecepatan motor). TIDAK membahas pemodelan sistem fisik (milik Buku 70 (Kontrol Mekatronika dan Robotika)), tidak membahas PID secara detail (milik Buku 74 (Kontrol Mekatronika dan Robotika)), dan tidak membahas desain DCS/SCADA dan supervisori (milik rumpun PLC, SCADA, dan Otomasi Pabrik)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator; Bukti, data, dan contoh pendukung elemen sistem kendali (plant, sensor, controller, actuator; Salah tafsir yang lazim mengenai elemen sistem kendali (plant, sensor, controller, actuator; Perbandingan dengan pendekatan lain dalam elemen sistem kendali (plant, sensor, controller, actuator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok elemen sistem kendali (plant tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok hubungan dasar elemen sistem kendali (plant pada subbab ini</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti elemen sistem kendali (plant, sensor, controller, actuator sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — elemen sistem kendali (plant; sensor; controller — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur elemen sistem kendali (plant, sensor, controller, actuator diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi elemen sistem kendali (plant, sensor, controller, actuator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus elemen sistem kendali (plant dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada elemen sistem kendali (plant, sensor, controller, actuator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data elemen sistem kendali (plant yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang elemen sistem kendali (plant, sensor, controller, actuator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, elemen sistem kendali (plant, sensor, controller, actuator meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil elemen sistem kendali (plant, sensor, controller, actuator sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada elemen sistem kendali (plant, sensor, controller, actuator rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok elemen sistem kendali (plant tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung elemen sistem kendali (plant pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah elemen sistem kendali (plant, sensor, controller, actuator, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks elemen sistem kendali (plant, sensor, controller, actuator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator yang memuat elemen sistem kendali (plant: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada elemen sistem kendali (plant, sensor, controller, actuator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada elemen sistem kendali (plant diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator") dan subbab berikutnya ("Salah tafsir yang lazim mengenai elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil elemen sistem kendali (plant dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai elemen sistem kendali (plant dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti elemen sistem kendali (plant, sensor, controller, actuator sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — elemen sistem kendali (plant; sensor; controller — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur elemen sistem kendali (plant, sensor, controller, actuator diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi elemen sistem kendali (plant, sensor, controller, actuator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus elemen sistem kendali (plant dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada elemen sistem kendali (plant, sensor, controller, actuator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data elemen sistem kendali (plant yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang elemen sistem kendali (plant, sensor, controller, actuator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung elemen sistem kendali (plant, sensor, controller, actuator") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil elemen sistem kendali (plant, sensor, controller, actuator sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada elemen sistem kendali (plant, sensor, controller, actuator rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tunak ditentukan tipe sistem dan bentuk masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Pada akhir subbab, pembaca sanggup membedakan elemen sistem kendali (plant dari sensor dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam elemen sistem kendali (plant dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah elemen sistem kendali (plant, sensor, controller, actuator, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks elemen sistem kendali (plant, sensor, controller, actuator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator yang memuat elemen sistem kendali (plant: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada elemen sistem kendali (plant, sensor, controller, actuator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada elemen sistem kendali (plant diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai elemen sistem kendali (plant, sensor, controller, actuator") dan subbab berikutnya ("Sintesis sementara mengenai elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok elemen sistem kendali (plant tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai elemen sistem kendali (plant dalam batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti elemen sistem kendali (plant, sensor, controller, actuator sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (elemen sistem kendali (plant; sensor; controller) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur elemen sistem kendali (plant, sensor, controller, actuator diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi elemen sistem kendali (plant, sensor, controller, actuator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus elemen sistem kendali (plant dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada elemen sistem kendali (plant, sensor, controller, actuator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data elemen sistem kendali (plant yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang elemen sistem kendali (plant, sensor, controller, actuator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang elemen sistem kendali (plant, sensor, controller, actuator untuk dipakai pada bab berikutnya, "Keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil elemen sistem kendali (plant, sensor, controller, actuator sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian jenis aksi kendali (on-off, regulator kontinu) dan kedudukannya dalam bab ini; Mekanisme jenis aksi kendali (on-off, regulator kontinu) langkah demi langkah; Sejarah singkat pemahaman tentang jenis aksi kendali (on-off, regulator kontinu); Teknik pengukuran yang terkait dengan jenis aksi kendali (on-off, regulator kontinu). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jenis aksi kendali (on-off, regulator kontinu) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jenis aksi kendali (on-off, regulator kontinu) secara tepat dalam rangkaian keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jenis aksi kendali (on-off tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jenis aksi kendali (on-off dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini</li>
    <li>Pokok regulator kontinu) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jenis aksi kendali (on-off, regulator kontinu), dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (jenis aksi kendali (on-off; regulator kontinu)) diurai lebih dulu, sebab kekeliruan pada keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jenis aksi kendali (on-off, regulator kontinu).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jenis aksi kendali (on-off, regulator kontinu), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini yang memuat jenis aksi kendali (on-off: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada jenis aksi kendali (on-off, regulator kontinu) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jenis aksi kendali (on-off diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jenis aksi kendali (on-off, regulator kontinu), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme jenis aksi kendali (on-off, regulator kontinu) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jenis aksi kendali (on-off, regulator kontinu) meletakkan bekal bagi seluruh rangkaian keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme jenis aksi kendali (on-off, regulator kontinu) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme jenis aksi kendali (on-off, regulator kontinu) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jenis aksi kendali (on-off, regulator kontinu) secara tepat dalam rangkaian keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jenis aksi kendali (on-off dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme jenis aksi kendali (on-off dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini</li>
    <li>Pokok regulator kontinu) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jenis aksi kendali (on-off, regulator kontinu) dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (jenis aksi kendali (on-off; regulator kontinu)) diurai lebih dulu, sebab kekeliruan pada keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jenis aksi kendali (on-off, regulator kontinu) bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jenis aksi kendali (on-off, regulator kontinu) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini diambil kasus yang memuat jenis aksi kendali (on-off, lalu jenis aksi kendali (on-off, regulator kontinu) dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jenis aksi kendali (on-off dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jenis aksi kendali (on-off, regulator kontinu) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian jenis aksi kendali (on-off, regulator kontinu) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jenis aksi kendali (on-off, regulator kontinu)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian jenis aksi kendali (on-off, regulator kontinu) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, jenis aksi kendali (on-off, regulator kontinu) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang jenis aksi kendali (on-off, regulator kontinu)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jenis aksi kendali (on-off, regulator kontinu), kekeliruan khas pembaca adalah tertukar antara jenis aksi kendali (on-off dan regulator kontinu), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang jenis aksi kendali (on-off, regulator kontinu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jenis aksi kendali (on-off, regulator kontinu) secara tepat dalam rangkaian keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jenis aksi kendali (on-off tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jenis aksi kendali (on-off dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini</li>
    <li>Pokok regulator kontinu) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jenis aksi kendali (on-off, regulator kontinu), dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — jenis aksi kendali (on-off; regulator kontinu) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jenis aksi kendali (on-off, regulator kontinu).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jenis aksi kendali (on-off, regulator kontinu), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini yang memuat jenis aksi kendali (on-off: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada jenis aksi kendali (on-off, regulator kontinu) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jenis aksi kendali (on-off diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jenis aksi kendali (on-off, regulator kontinu), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme jenis aksi kendali (on-off, regulator kontinu) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan jenis aksi kendali (on-off, regulator kontinu)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme jenis aksi kendali (on-off, regulator kontinu) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, jenis aksi kendali (on-off, regulator kontinu) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan jenis aksi kendali (on-off, regulator kontinu)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan jenis aksi kendali (on-off, regulator kontinu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jenis aksi kendali (on-off, regulator kontinu) secara tepat dalam rangkaian keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jenis aksi kendali (on-off dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan jenis aksi kendali (on-off dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini</li>
    <li>Pokok regulator kontinu) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jenis aksi kendali (on-off, regulator kontinu), dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — jenis aksi kendali (on-off; regulator kontinu) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jenis aksi kendali (on-off, regulator kontinu).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jenis aksi kendali (on-off, regulator kontinu), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini yang memuat jenis aksi kendali (on-off: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada jenis aksi kendali (on-off, regulator kontinu) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jenis aksi kendali (on-off diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jenis aksi kendali (on-off, regulator kontinu), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang jenis aksi kendali (on-off, regulator kontinu)") dan subbab berikutnya ("Sintesis sementara mengenai jenis aksi kendali (on-off, regulator kontinu)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang jenis aksi kendali (on-off, regulator kontinu)" sebagai bekal masuk; tanpa bekal itu, jenis aksi kendali (on-off, regulator kontinu) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai jenis aksi kendali (on-off, regulator kontinu)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada jenis aksi kendali (on-off, regulator kontinu) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai jenis aksi kendali (on-off, regulator kontinu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jenis aksi kendali (on-off, regulator kontinu) secara tepat dalam rangkaian keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan jenis aksi kendali (on-off dari regulator kontinu) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai jenis aksi kendali (on-off dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini</li>
    <li>Pokok regulator kontinu) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jenis aksi kendali (on-off, regulator kontinu) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (jenis aksi kendali (on-off; regulator kontinu)) diurai lebih dulu, sebab kekeliruan pada keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jenis aksi kendali (on-off, regulator kontinu) diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jenis aksi kendali (on-off, regulator kontinu) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jenis aksi kendali (on-off dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada jenis aksi kendali (on-off, regulator kontinu), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jenis aksi kendali (on-off yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jenis aksi kendali (on-off, regulator kontinu) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan jenis aksi kendali (on-off, regulator kontinu)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan jenis aksi kendali (on-off, regulator kontinu)" sebagai bekal masuk; tanpa bekal itu, jenis aksi kendali (on-off, regulator kontinu) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan jenis aksi kendali (on-off, regulator kontinu) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jenis aksi kendali (on-off, regulator kontinu) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor); Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor); Pertanyaan terbuka terkait contoh loop industri (level tangki, suhu oven, kecepatan motor). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh loop industri (level tangki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian contoh loop industri (level tangki dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (contoh loop industri (level tangki; suhu oven; kecepatan motor)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh loop industri (level tangki, suhu oven, kecepatan motor) diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh loop industri (level tangki, suhu oven, kecepatan motor) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh loop industri (level tangki dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh loop industri (level tangki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh loop industri (level tangki, suhu oven, kecepatan motor) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh loop industri (level tangki, suhu oven, kecepatan motor) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Pada akhir subbab, pembaca sanggup membedakan contoh loop industri (level tangki dari suhu oven dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh loop industri (level tangki pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh loop industri (level tangki, suhu oven, kecepatan motor) diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh loop industri (level tangki, suhu oven, kecepatan motor) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh loop industri (level tangki dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada contoh loop industri (level tangki, suhu oven, kecepatan motor), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh loop industri (level tangki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh loop industri (level tangki, suhu oven, kecepatan motor) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab sebelumnya ("Pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh loop industri (level tangki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok kegagalan model contoh loop industri (level tangki pada subbab ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh loop industri (level tangki, suhu oven, kecepatan motor) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh loop industri (level tangki, suhu oven, kecepatan motor) bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) diambil kasus yang memuat contoh loop industri (level tangki, lalu contoh loop industri (level tangki, suhu oven, kecepatan motor) dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh loop industri (level tangki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh loop industri (level tangki, suhu oven, kecepatan motor) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Pertanyaan terbuka terkait contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh loop industri (level tangki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait contoh loop industri (level tangki dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh loop industri (level tangki, suhu oven, kecepatan motor), dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) yang memuat contoh loop industri (level tangki: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada contoh loop industri (level tangki, suhu oven, kecepatan motor) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh loop industri (level tangki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh loop industri (level tangki dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh loop industri (level tangki, suhu oven, kecepatan motor), dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) yang memuat contoh loop industri (level tangki: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada contoh loop industri (level tangki, suhu oven, kecepatan motor) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh loop industri (level tangki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh loop industri (level tangki, suhu oven, kecepatan motor) dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh loop industri (level tangki, suhu oven, kecepatan motor) bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) diambil kasus yang memuat contoh loop industri (level tangki, lalu contoh loop industri (level tangki, suhu oven, kecepatan motor) dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh loop industri (level tangki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh loop industri (level tangki, suhu oven, kecepatan motor) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Sintesis sementara mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh loop industri (level tangki dalam bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh loop industri (level tangki, suhu oven, kecepatan motor) dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh loop industri (level tangki, suhu oven, kecepatan motor) bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) diambil kasus yang memuat contoh loop industri (level tangki, lalu contoh loop industri (level tangki, suhu oven, kecepatan motor) dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh loop industri (level tangki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh loop industri (level tangki, suhu oven, kecepatan motor) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah; Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata; Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan; Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai umpan balik negatif — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme umpan balik negatif dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: umpan balik negatif dan efeknya (pelemahan gangguan dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada umpan balik negatif dan efeknya (pelemahan gangguan bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal umpan balik negatif dan efeknya (pelemahan gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan diambil kasus yang memuat umpan balik negatif, lalu umpan balik negatif dan efeknya (pelemahan gangguan dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data umpan balik negatif dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga umpan balik negatif dan efeknya (pelemahan gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab berikutnya ("Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, umpan balik negatif dan efeknya (pelemahan gangguan meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Ke depan, hasilnya diteruskan ke "Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada umpan balik negatif dan efeknya (pelemahan gangguan, kekeliruan khas pembaca adalah tertukar antara umpan balik negatif dan efeknya (pelemahan gangguan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok umpan balik negatif tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan umpan balik negatif dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok kegagalan model umpan balik negatif pada subbab ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang umpan balik negatif dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: umpan balik negatif dan efeknya (pelemahan gangguan dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada umpan balik negatif dan efeknya (pelemahan gangguan bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal umpan balik negatif dan efeknya (pelemahan gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan diambil kasus yang memuat umpan balik negatif, lalu umpan balik negatif dan efeknya (pelemahan gangguan dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data umpan balik negatif dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga umpan balik negatif dan efeknya (pelemahan gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam umpan balik negatif dalam perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami umpan balik negatif dan efeknya (pelemahan gangguan untuk dipakai pada bab berikutnya, "Keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor); Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata; Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh loop industri (level tangki tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian contoh loop industri (level tangki dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh loop industri (level tangki, suhu oven, kecepatan motor), dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (contoh loop industri (level tangki; suhu oven; kecepatan motor)) diurai lebih dulu, sebab kekeliruan pada keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini yang memuat contoh loop industri (level tangki: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada contoh loop industri (level tangki, suhu oven, kecepatan motor) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh loop industri (level tangki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh loop industri (level tangki, suhu oven, kecepatan motor) meletakkan bekal bagi seluruh rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan contoh loop industri (level tangki dari suhu oven dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh loop industri (level tangki pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh loop industri (level tangki, suhu oven, kecepatan motor) dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh loop industri (level tangki, suhu oven, kecepatan motor) bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini diambil kasus yang memuat contoh loop industri (level tangki, lalu contoh loop industri (level tangki, suhu oven, kecepatan motor) dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh loop industri (level tangki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh loop industri (level tangki, suhu oven, kecepatan motor) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian contoh loop industri (level tangki, suhu oven, kecepatan motor) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh loop industri (level tangki dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh loop industri (level tangki, suhu oven, kecepatan motor), dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (contoh loop industri (level tangki; suhu oven; kecepatan motor)) diurai lebih dulu, sebab kekeliruan pada keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini yang memuat contoh loop industri (level tangki: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada contoh loop industri (level tangki, suhu oven, kecepatan motor) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh loop industri (level tangki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh loop industri (level tangki, suhu oven, kecepatan motor) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan contoh loop industri (level tangki dari suhu oven dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh loop industri (level tangki dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh loop industri (level tangki, suhu oven, kecepatan motor), dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini yang memuat contoh loop industri (level tangki: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada contoh loop industri (level tangki, suhu oven, kecepatan motor) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh loop industri (level tangki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh loop industri (level tangki tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan contoh loop industri (level tangki dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh loop industri (level tangki, suhu oven, kecepatan motor), dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini yang memuat contoh loop industri (level tangki: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada contoh loop industri (level tangki, suhu oven, kecepatan motor) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh loop industri (level tangki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh loop industri (level tangki, suhu oven, kecepatan motor) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh loop industri (level tangki, suhu oven, kecepatan motor), dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (contoh loop industri (level tangki; suhu oven; kecepatan motor)) diurai lebih dulu, sebab kekeliruan pada keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini yang memuat contoh loop industri (level tangki: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada contoh loop industri (level tangki, suhu oven, kecepatan motor) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh loop industri (level tangki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh loop industri (level tangki, suhu oven, kecepatan motor), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Sintesis sementara mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh loop industri (level tangki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh loop industri (level tangki dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh loop industri (level tangki, suhu oven, kecepatan motor) diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh loop industri (level tangki, suhu oven, kecepatan motor) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh loop industri (level tangki dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada contoh loop industri (level tangki, suhu oven, kecepatan motor), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh loop industri (level tangki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh loop industri (level tangki, suhu oven, kecepatan motor) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata; Batas keabsahan dan kegagalan model signal-flow graph pengantar (aturan Mason sekilas); Salah tafsir yang lazim mengenai signal-flow graph pengantar (aturan Mason sekilas); Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai signal-flow graph pengantar (aturan Mason sekilas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah signal-flow graph pengantar (aturan Mason sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — signal-flow graph pengantar (aturan Mason sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks signal-flow graph pengantar (aturan Mason sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas) yang memuat signal-flow graph pengantar (aturan Mason sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada signal-flow graph pengantar (aturan Mason sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada signal-flow graph pengantar (aturan Mason sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, signal-flow graph pengantar (aturan Mason sekilas) meletakkan bekal bagi seluruh rangkaian model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada signal-flow graph pengantar (aturan Mason sekilas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil signal-flow graph pengantar (aturan Mason sekilas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Pokok kegagalan model signal-flow graph pengantar (aturan Mason sekilas) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: signal-flow graph pengantar (aturan Mason sekilas) dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — signal-flow graph pengantar (aturan Mason sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada signal-flow graph pengantar (aturan Mason sekilas) bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal signal-flow graph pengantar (aturan Mason sekilas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas) diambil kasus yang memuat signal-flow graph pengantar (aturan Mason sekilas), lalu signal-flow graph pengantar (aturan Mason sekilas) dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data signal-flow graph pengantar (aturan Mason sekilas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga signal-flow graph pengantar (aturan Mason sekilas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas) dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Pada akhir subbab, pembaca sanggup membedakan signal-flow graph pengantar (aturan Mason sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai signal-flow graph pengantar (aturan Mason sekilas) dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti signal-flow graph pengantar (aturan Mason sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — signal-flow graph pengantar (aturan Mason sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur signal-flow graph pengantar (aturan Mason sekilas) diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi signal-flow graph pengantar (aturan Mason sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus signal-flow graph pengantar (aturan Mason sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada signal-flow graph pengantar (aturan Mason sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data signal-flow graph pengantar (aturan Mason sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang signal-flow graph pengantar (aturan Mason sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model signal-flow graph pengantar (aturan Mason sekilas)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model signal-flow graph pengantar (aturan Mason sekilas)" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil signal-flow graph pengantar (aturan Mason sekilas) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada signal-flow graph pengantar (aturan Mason sekilas) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Pada akhir subbab, pembaca sanggup membedakan signal-flow graph pengantar (aturan Mason sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas) dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti signal-flow graph pengantar (aturan Mason sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — signal-flow graph pengantar (aturan Mason sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur signal-flow graph pengantar (aturan Mason sekilas) diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi signal-flow graph pengantar (aturan Mason sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus signal-flow graph pengantar (aturan Mason sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada signal-flow graph pengantar (aturan Mason sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data signal-flow graph pengantar (aturan Mason sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang signal-flow graph pengantar (aturan Mason sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai signal-flow graph pengantar (aturan Mason sekilas)") dan subbab berikutnya ("Sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai signal-flow graph pengantar (aturan Mason sekilas)" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil signal-flow graph pengantar (aturan Mason sekilas) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada signal-flow graph pengantar (aturan Mason sekilas) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil signal-flow graph pengantar (aturan Mason sekilas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas) dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti signal-flow graph pengantar (aturan Mason sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — signal-flow graph pengantar (aturan Mason sekilas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur signal-flow graph pengantar (aturan Mason sekilas) diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi signal-flow graph pengantar (aturan Mason sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus signal-flow graph pengantar (aturan Mason sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada signal-flow graph pengantar (aturan Mason sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data signal-flow graph pengantar (aturan Mason sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang signal-flow graph pengantar (aturan Mason sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk signal-flow graph pengantar (aturan Mason sekilas) untuk dipakai pada bab berikutnya, "Pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil signal-flow graph pengantar (aturan Mason sekilas) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan; Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah; Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian umpan balik negatif dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, umpan balik negatif dan efeknya (pelemahan gangguan meletakkan bekal bagi seluruh rangkaian pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok hubungan dasar umpan balik negatif pada subbab ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme umpan balik negatif dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada umpan balik negatif dan efeknya (pelemahan gangguan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok umpan balik negatif tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok kegagalan model umpan balik negatif pada subbab ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: umpan balik negatif dan efeknya (pelemahan gangguan dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (umpan balik negatif; efeknya (pelemahan gangguan) diurai lebih dulu, sebab kekeliruan pada pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada umpan balik negatif dan efeknya (pelemahan gangguan bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal umpan balik negatif dan efeknya (pelemahan gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan diambil kasus yang memuat umpan balik negatif, lalu umpan balik negatif dan efeknya (pelemahan gangguan dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data umpan balik negatif dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga umpan balik negatif dan efeknya (pelemahan gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai umpan balik negatif — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai umpan balik negatif dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Sintesis sementara mengenai umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai umpan balik negatif dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: umpan balik negatif dan efeknya (pelemahan gangguan dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (umpan balik negatif; efeknya (pelemahan gangguan) diurai lebih dulu, sebab kekeliruan pada pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada umpan balik negatif dan efeknya (pelemahan gangguan bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal umpan balik negatif dan efeknya (pelemahan gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan diambil kasus yang memuat umpan balik negatif, lalu umpan balik negatif dan efeknya (pelemahan gangguan dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data umpan balik negatif dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga umpan balik negatif dan efeknya (pelemahan gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan untuk dipakai pada bab berikutnya, "Keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: umpan balik negatif dan efeknya (pelemahan gangguan dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini; Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah; Bukti, data, dan contoh pendukung umpan balik negatif dan efeknya (pelemahan gangguan; Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian umpan balik negatif dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: umpan balik negatif dan efeknya (pelemahan gangguan dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada umpan balik negatif dan efeknya (pelemahan gangguan bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal umpan balik negatif dan efeknya (pelemahan gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini diambil kasus yang memuat umpan balik negatif, lalu umpan balik negatif dan efeknya (pelemahan gangguan dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data umpan balik negatif dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga umpan balik negatif dan efeknya (pelemahan gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, umpan balik negatif dan efeknya (pelemahan gangguan meletakkan bekal bagi seluruh rangkaian keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme umpan balik negatif dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok efeknya (pelemahan gangguan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian umpan balik negatif dan efeknya (pelemahan gangguan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok umpan balik negatif tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung umpan balik negatif pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah") dan subbab berikutnya ("Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan umpan balik negatif dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Pertanyaan terbuka terkait umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai umpan balik negatif — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait umpan balik negatif dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan umpan balik negatif dan efeknya (pelemahan gangguan dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian elemen sistem kendali (plant, sensor, controller, actuator dan kedudukannya dalam bab ini; Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata; Batas keabsahan dan kegagalan model elemen sistem kendali (plant, sensor, controller, actuator; Pertanyaan terbuka terkait elemen sistem kendali (plant, sensor, controller, actuator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian elemen sistem kendali (plant, sensor, controller, actuator dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil elemen sistem kendali (plant dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian elemen sistem kendali (plant dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: elemen sistem kendali (plant, sensor, controller, actuator dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada elemen sistem kendali (plant, sensor, controller, actuator bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal elemen sistem kendali (plant, sensor, controller, actuator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator diambil kasus yang memuat elemen sistem kendali (plant, lalu elemen sistem kendali (plant, sensor, controller, actuator dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data elemen sistem kendali (plant dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga elemen sistem kendali (plant, sensor, controller, actuator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab berikutnya ("Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, elemen sistem kendali (plant, sensor, controller, actuator meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ke depan, hasilnya diteruskan ke "Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil elemen sistem kendali (plant dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan elemen sistem kendali (plant dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: elemen sistem kendali (plant, sensor, controller, actuator dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada elemen sistem kendali (plant, sensor, controller, actuator bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal elemen sistem kendali (plant, sensor, controller, actuator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator diambil kasus yang memuat elemen sistem kendali (plant, lalu elemen sistem kendali (plant, sensor, controller, actuator dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data elemen sistem kendali (plant dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga elemen sistem kendali (plant, sensor, controller, actuator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Pengertian elemen sistem kendali (plant, sensor, controller, actuator dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian elemen sistem kendali (plant, sensor, controller, actuator dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada elemen sistem kendali (plant, sensor, controller, actuator, kekeliruan khas pembaca adalah tertukar antara elemen sistem kendali (plant dan sensor, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil elemen sistem kendali (plant dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok kegagalan model elemen sistem kendali (plant pada subbab ini</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah elemen sistem kendali (plant, sensor, controller, actuator, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — elemen sistem kendali (plant; sensor; controller — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks elemen sistem kendali (plant, sensor, controller, actuator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator yang memuat elemen sistem kendali (plant: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada elemen sistem kendali (plant, sensor, controller, actuator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada elemen sistem kendali (plant diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok elemen sistem kendali (plant tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait elemen sistem kendali (plant dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti elemen sistem kendali (plant, sensor, controller, actuator sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (elemen sistem kendali (plant; sensor; controller) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur elemen sistem kendali (plant, sensor, controller, actuator diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi elemen sistem kendali (plant, sensor, controller, actuator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus elemen sistem kendali (plant dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada elemen sistem kendali (plant, sensor, controller, actuator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data elemen sistem kendali (plant yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang elemen sistem kendali (plant, sensor, controller, actuator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model elemen sistem kendali (plant, sensor, controller, actuator") dan subbab berikutnya ("Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil elemen sistem kendali (plant, sensor, controller, actuator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Pada akhir subbab, pembaca sanggup membedakan elemen sistem kendali (plant dari sensor dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang elemen sistem kendali (plant dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti elemen sistem kendali (plant, sensor, controller, actuator sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (elemen sistem kendali (plant; sensor; controller) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur elemen sistem kendali (plant, sensor, controller, actuator diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi elemen sistem kendali (plant, sensor, controller, actuator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus elemen sistem kendali (plant dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada elemen sistem kendali (plant, sensor, controller, actuator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data elemen sistem kendali (plant yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang elemen sistem kendali (plant, sensor, controller, actuator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait elemen sistem kendali (plant, sensor, controller, actuator") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil elemen sistem kendali (plant, sensor, controller, actuator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai elemen sistem kendali (plant — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan elemen sistem kendali (plant dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah elemen sistem kendali (plant, sensor, controller, actuator, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks elemen sistem kendali (plant, sensor, controller, actuator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator yang memuat elemen sistem kendali (plant: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada elemen sistem kendali (plant, sensor, controller, actuator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada elemen sistem kendali (plant diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator") dan subbab berikutnya ("Sintesis sementara mengenai elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada elemen sistem kendali (plant, sensor, controller, actuator ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok elemen sistem kendali (plant tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai elemen sistem kendali (plant dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti elemen sistem kendali (plant, sensor, controller, actuator sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur elemen sistem kendali (plant, sensor, controller, actuator diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi elemen sistem kendali (plant, sensor, controller, actuator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus elemen sistem kendali (plant dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada elemen sistem kendali (plant, sensor, controller, actuator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data elemen sistem kendali (plant yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang elemen sistem kendali (plant, sensor, controller, actuator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami elemen sistem kendali (plant, sensor, controller, actuator untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil elemen sistem kendali (plant, sensor, controller, actuator sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan; Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah; Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata; Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok hubungan dasar umpan balik negatif pada subbab ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab berikutnya ("Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, umpan balik negatif dan efeknya (pelemahan gangguan meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Ke depan, hasilnya diteruskan ke "Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada umpan balik negatif dan efeknya (pelemahan gangguan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme umpan balik negatif dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PID menggabungkan koreksi kini, lampau, dan antisipasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai umpan balik negatif — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan umpan balik negatif dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme umpan balik negatif dan efeknya (pelemahan gangguan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada umpan balik negatif dan efeknya (pelemahan gangguan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok kegagalan model umpan balik negatif pada subbab ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (umpan balik negatif; efeknya (pelemahan gangguan) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan umpan balik negatif dan efeknya (pelemahan gangguan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok umpan balik negatif tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang umpan balik negatif dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai umpan balik negatif — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan umpan balik negatif dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (umpan balik negatif; efeknya (pelemahan gangguan) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam umpan balik negatif dalam batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang umpan balik negatif dan efeknya (pelemahan gangguan untuk dipakai pada bab berikutnya, "Model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung konsep sistem kendali: loop terbuka versus loop tertutup; Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata; Batas keabsahan dan kegagalan model konsep sistem kendali: loop terbuka versus loop tertutup; Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Pada akhir subbab, pembaca sanggup membedakan konsep sistem kendali: loop terbuka versus loop tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung konsep sistem kendali: loop terbuka versus loop tertutup pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konsep sistem kendali: loop terbuka versus loop tertutup sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — konsep sistem kendali: loop terbuka versus loop tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konsep sistem kendali: loop terbuka versus loop tertutup diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konsep sistem kendali: loop terbuka versus loop tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konsep sistem kendali: loop terbuka versus loop tertutup dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada konsep sistem kendali: loop terbuka versus loop tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konsep sistem kendali: loop terbuka versus loop tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konsep sistem kendali: loop terbuka versus loop tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, konsep sistem kendali: loop terbuka versus loop tertutup meletakkan bekal bagi seluruh rangkaian model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Ke depan, hasilnya diteruskan ke "Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konsep sistem kendali: loop terbuka versus loop tertutup sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Pada akhir subbab, pembaca sanggup membedakan konsep sistem kendali: loop terbuka versus loop tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konsep sistem kendali: loop terbuka versus loop tertutup sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — konsep sistem kendali: loop terbuka versus loop tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konsep sistem kendali: loop terbuka versus loop tertutup diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konsep sistem kendali: loop terbuka versus loop tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konsep sistem kendali: loop terbuka versus loop tertutup dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada konsep sistem kendali: loop terbuka versus loop tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konsep sistem kendali: loop terbuka versus loop tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konsep sistem kendali: loop terbuka versus loop tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung konsep sistem kendali: loop terbuka versus loop tertutup") dan subbab berikutnya ("Batas keabsahan dan kegagalan model konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung konsep sistem kendali: loop terbuka versus loop tertutup" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model konsep sistem kendali: loop terbuka versus loop tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konsep sistem kendali: loop terbuka versus loop tertutup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konsep sistem kendali: loop terbuka versus loop tertutup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok konsep sistem kendali: loop terbuka versus loop tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Pokok kegagalan model konsep sistem kendali: loop terbuka versus loop tertutup pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konsep sistem kendali: loop terbuka versus loop tertutup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — konsep sistem kendali: loop terbuka versus loop tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konsep sistem kendali: loop terbuka versus loop tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup yang memuat konsep sistem kendali: loop terbuka versus loop tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada konsep sistem kendali: loop terbuka versus loop tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konsep sistem kendali: loop terbuka versus loop tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Ruang subbab sebelumnya ("Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konsep sistem kendali: loop terbuka versus loop tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konsep sistem kendali: loop terbuka versus loop tertutup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — konsep sistem kendali: loop terbuka versus loop tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konsep sistem kendali: loop terbuka versus loop tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup yang memuat konsep sistem kendali: loop terbuka versus loop tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada konsep sistem kendali: loop terbuka versus loop tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konsep sistem kendali: loop terbuka versus loop tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model konsep sistem kendali: loop terbuka versus loop tertutup") dan subbab berikutnya ("Sejarah singkat pemahaman tentang konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model konsep sistem kendali: loop terbuka versus loop tertutup" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang konsep sistem kendali: loop terbuka versus loop tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil konsep sistem kendali: loop terbuka versus loop tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang konsep sistem kendali: loop terbuka versus loop tertutup dalam model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konsep sistem kendali: loop terbuka versus loop tertutup sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — konsep sistem kendali: loop terbuka versus loop tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konsep sistem kendali: loop terbuka versus loop tertutup diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konsep sistem kendali: loop terbuka versus loop tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konsep sistem kendali: loop terbuka versus loop tertutup dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada konsep sistem kendali: loop terbuka versus loop tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konsep sistem kendali: loop terbuka versus loop tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konsep sistem kendali: loop terbuka versus loop tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk konsep sistem kendali: loop terbuka versus loop tertutup untuk dipakai pada bab berikutnya, "Pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konsep sistem kendali: loop terbuka versus loop tertutup sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme konsep sistem kendali: loop terbuka versus loop tertutup langkah demi langkah; Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata; Salah tafsir yang lazim mengenai konsep sistem kendali: loop terbuka versus loop tertutup; Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme konsep sistem kendali: loop terbuka versus loop tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Pada akhir subbab, pembaca sanggup membedakan konsep sistem kendali: loop terbuka versus loop tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme konsep sistem kendali: loop terbuka versus loop tertutup langkah demi langkah dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: konsep sistem kendali: loop terbuka versus loop tertutup dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (konsep sistem kendali: loop terbuka versus loop tertutup) diurai lebih dulu, sebab kekeliruan pada pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada konsep sistem kendali: loop terbuka versus loop tertutup bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal konsep sistem kendali: loop terbuka versus loop tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup diambil kasus yang memuat konsep sistem kendali: loop terbuka versus loop tertutup, lalu konsep sistem kendali: loop terbuka versus loop tertutup dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data konsep sistem kendali: loop terbuka versus loop tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga konsep sistem kendali: loop terbuka versus loop tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Ruang subbab berikutnya ("Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, konsep sistem kendali: loop terbuka versus loop tertutup meletakkan bekal bagi seluruh rangkaian pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Ke depan, hasilnya diteruskan ke "Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada konsep sistem kendali: loop terbuka versus loop tertutup, kekeliruan khas pembaca adalah tertukar antara konsep sistem kendali: loop terbuka versus loop tertutup dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konsep sistem kendali: loop terbuka versus loop tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: konsep sistem kendali: loop terbuka versus loop tertutup dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (konsep sistem kendali: loop terbuka versus loop tertutup) diurai lebih dulu, sebab kekeliruan pada pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada konsep sistem kendali: loop terbuka versus loop tertutup bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal konsep sistem kendali: loop terbuka versus loop tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup diambil kasus yang memuat konsep sistem kendali: loop terbuka versus loop tertutup, lalu konsep sistem kendali: loop terbuka versus loop tertutup dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data konsep sistem kendali: loop terbuka versus loop tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga konsep sistem kendali: loop terbuka versus loop tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Ruang subbab sebelumnya ("Mekanisme konsep sistem kendali: loop terbuka versus loop tertutup langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme konsep sistem kendali: loop terbuka versus loop tertutup langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai konsep sistem kendali: loop terbuka versus loop tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada konsep sistem kendali: loop terbuka versus loop tertutup, kekeliruan khas pembaca adalah tertukar antara konsep sistem kendali: loop terbuka versus loop tertutup dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Pada akhir subbab, pembaca sanggup membedakan konsep sistem kendali: loop terbuka versus loop tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai konsep sistem kendali: loop terbuka versus loop tertutup dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konsep sistem kendali: loop terbuka versus loop tertutup sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — konsep sistem kendali: loop terbuka versus loop tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konsep sistem kendali: loop terbuka versus loop tertutup diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konsep sistem kendali: loop terbuka versus loop tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konsep sistem kendali: loop terbuka versus loop tertutup dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada konsep sistem kendali: loop terbuka versus loop tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konsep sistem kendali: loop terbuka versus loop tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konsep sistem kendali: loop terbuka versus loop tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Ruang subbab sebelumnya ("Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan konsep sistem kendali: loop terbuka versus loop tertutup pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konsep sistem kendali: loop terbuka versus loop tertutup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konsep sistem kendali: loop terbuka versus loop tertutup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tunak ditentukan tipe sistem dan bentuk masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil konsep sistem kendali: loop terbuka versus loop tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konsep sistem kendali: loop terbuka versus loop tertutup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (konsep sistem kendali: loop terbuka versus loop tertutup) diurai lebih dulu, sebab kekeliruan pada pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konsep sistem kendali: loop terbuka versus loop tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup yang memuat konsep sistem kendali: loop terbuka versus loop tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada konsep sistem kendali: loop terbuka versus loop tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konsep sistem kendali: loop terbuka versus loop tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai konsep sistem kendali: loop terbuka versus loop tertutup") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai konsep sistem kendali: loop terbuka versus loop tertutup" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan konsep sistem kendali: loop terbuka versus loop tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Pada akhir subbab, pembaca sanggup membedakan konsep sistem kendali: loop terbuka versus loop tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan konsep sistem kendali: loop terbuka versus loop tertutup dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konsep sistem kendali: loop terbuka versus loop tertutup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (konsep sistem kendali: loop terbuka versus loop tertutup) diurai lebih dulu, sebab kekeliruan pada pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konsep sistem kendali: loop terbuka versus loop tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup yang memuat konsep sistem kendali: loop terbuka versus loop tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada konsep sistem kendali: loop terbuka versus loop tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konsep sistem kendali: loop terbuka versus loop tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konsep sistem kendali: loop terbuka versus loop tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup") dan subbab berikutnya ("Sintesis sementara mengenai konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait konsep sistem kendali: loop terbuka versus loop tertutup" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai konsep sistem kendali: loop terbuka versus loop tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada konsep sistem kendali: loop terbuka versus loop tertutup ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai konsep sistem kendali: loop terbuka versus loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konsep sistem kendali: loop terbuka versus loop tertutup secara tepat dalam rangkaian pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Pada akhir subbab, pembaca sanggup membedakan konsep sistem kendali: loop terbuka versus loop tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai konsep sistem kendali: loop terbuka versus loop tertutup dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: konsep sistem kendali: loop terbuka versus loop tertutup dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — konsep sistem kendali: loop terbuka versus loop tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada konsep sistem kendali: loop terbuka versus loop tertutup bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal konsep sistem kendali: loop terbuka versus loop tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup diambil kasus yang memuat konsep sistem kendali: loop terbuka versus loop tertutup, lalu konsep sistem kendali: loop terbuka versus loop tertutup dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data konsep sistem kendali: loop terbuka versus loop tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga konsep sistem kendali: loop terbuka versus loop tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan konsep sistem kendali: loop terbuka versus loop tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan konsep sistem kendali: loop terbuka versus loop tertutup" sebagai bekal masuk; tanpa bekal itu, konsep sistem kendali: loop terbuka versus loop tertutup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: konsep sistem kendali: loop terbuka versus loop tertutup dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator; Mekanisme elemen sistem kendali (plant, sensor, controller, actuator langkah demi langkah; Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata; Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil elemen sistem kendali (plant dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok hubungan dasar elemen sistem kendali (plant pada subbab ini</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah elemen sistem kendali (plant, sensor, controller, actuator, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks elemen sistem kendali (plant, sensor, controller, actuator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator yang memuat elemen sistem kendali (plant: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada elemen sistem kendali (plant, sensor, controller, actuator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada elemen sistem kendali (plant diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab berikutnya ("Mekanisme elemen sistem kendali (plant, sensor, controller, actuator langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, elemen sistem kendali (plant, sensor, controller, actuator meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Ke depan, hasilnya diteruskan ke "Mekanisme elemen sistem kendali (plant, sensor, controller, actuator langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada elemen sistem kendali (plant, sensor, controller, actuator ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme elemen sistem kendali (plant, sensor, controller, actuator langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Pada akhir subbab, pembaca sanggup membedakan elemen sistem kendali (plant dari sensor dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme elemen sistem kendali (plant dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: elemen sistem kendali (plant, sensor, controller, actuator dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (elemen sistem kendali (plant; sensor; controller) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada elemen sistem kendali (plant, sensor, controller, actuator bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal elemen sistem kendali (plant, sensor, controller, actuator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator diambil kasus yang memuat elemen sistem kendali (plant, lalu elemen sistem kendali (plant, sensor, controller, actuator dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data elemen sistem kendali (plant dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga elemen sistem kendali (plant, sensor, controller, actuator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator") dan subbab berikutnya ("Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada elemen sistem kendali (plant, sensor, controller, actuator, kekeliruan khas pembaca adalah tertukar antara elemen sistem kendali (plant dan sensor, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok elemen sistem kendali (plant tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan elemen sistem kendali (plant dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah elemen sistem kendali (plant, sensor, controller, actuator, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks elemen sistem kendali (plant, sensor, controller, actuator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator yang memuat elemen sistem kendali (plant: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada elemen sistem kendali (plant, sensor, controller, actuator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada elemen sistem kendali (plant diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada elemen sistem kendali (plant, sensor, controller, actuator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme elemen sistem kendali (plant, sensor, controller, actuator langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme elemen sistem kendali (plant, sensor, controller, actuator langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada elemen sistem kendali (plant, sensor, controller, actuator ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok elemen sistem kendali (plant tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang elemen sistem kendali (plant dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti elemen sistem kendali (plant, sensor, controller, actuator sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — elemen sistem kendali (plant; sensor; controller — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur elemen sistem kendali (plant, sensor, controller, actuator diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi elemen sistem kendali (plant, sensor, controller, actuator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus elemen sistem kendali (plant dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada elemen sistem kendali (plant, sensor, controller, actuator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data elemen sistem kendali (plant yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang elemen sistem kendali (plant, sensor, controller, actuator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Ruang subbab sebelumnya ("Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan elemen sistem kendali (plant, sensor, controller, actuator pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil elemen sistem kendali (plant, sensor, controller, actuator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan elemen sistem kendali (plant, sensor, controller, actuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan elemen sistem kendali (plant, sensor, controller, actuator secara tepat dalam rangkaian salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai elemen sistem kendali (plant — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan elemen sistem kendali (plant dalam salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator</li>
    <li>Pokok sensor pada subbab ini</li>
    <li>Pokok controller pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: elemen sistem kendali (plant, sensor, controller, actuator dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — elemen sistem kendali (plant; sensor; controller — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada elemen sistem kendali (plant, sensor, controller, actuator bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal elemen sistem kendali (plant, sensor, controller, actuator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator diambil kasus yang memuat elemen sistem kendali (plant, lalu elemen sistem kendali (plant, sensor, controller, actuator dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data elemen sistem kendali (plant dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga elemen sistem kendali (plant, sensor, controller, actuator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang elemen sistem kendali (plant, sensor, controller, actuator" sebagai bekal masuk; tanpa bekal itu, elemen sistem kendali (plant, sensor, controller, actuator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator untuk dipakai pada bab berikutnya, "Teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang elemen sistem kendali (plant, sensor, controller, actuator dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada elemen sistem kendali (plant, sensor, controller, actuator, kekeliruan khas pembaca adalah tertukar antara elemen sistem kendali (plant dan sensor, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan; Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan; Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan; Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok kegagalan model umpan balik negatif pada subbab ini</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, umpan balik negatif dan efeknya (pelemahan gangguan meletakkan bekal bagi seluruh rangkaian teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil umpan balik negatif dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai umpan balik negatif dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (umpan balik negatif; efeknya (pelemahan gangguan) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang umpan balik negatif dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: umpan balik negatif dan efeknya (pelemahan gangguan dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — umpan balik negatif; efeknya (pelemahan gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada umpan balik negatif dan efeknya (pelemahan gangguan bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal umpan balik negatif dan efeknya (pelemahan gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan diambil kasus yang memuat umpan balik negatif, lalu umpan balik negatif dan efeknya (pelemahan gangguan dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data umpan balik negatif dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga umpan balik negatif dan efeknya (pelemahan gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan umpan balik negatif dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah umpan balik negatif dan efeknya (pelemahan gangguan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks umpan balik negatif dan efeknya (pelemahan gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan yang memuat umpan balik negatif: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada umpan balik negatif dan efeknya (pelemahan gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada umpan balik negatif diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada umpan balik negatif dan efeknya (pelemahan gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada umpan balik negatif dan efeknya (pelemahan gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam umpan balik negatif dan efeknya (pelemahan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan umpan balik negatif dan efeknya (pelemahan gangguan secara tepat dalam rangkaian teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Pada akhir subbab, pembaca sanggup membedakan umpan balik negatif dari efeknya (pelemahan gangguan dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam umpan balik negatif dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan</li>
    <li>Pokok efeknya (pelemahan gangguan pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti umpan balik negatif dan efeknya (pelemahan gangguan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — umpan balik negatif; efeknya (pelemahan gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur umpan balik negatif dan efeknya (pelemahan gangguan diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi umpan balik negatif dan efeknya (pelemahan gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus umpan balik negatif dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada umpan balik negatif dan efeknya (pelemahan gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data umpan balik negatif yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang umpan balik negatif dan efeknya (pelemahan gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan umpan balik negatif dan efeknya (pelemahan gangguan" sebagai bekal masuk; tanpa bekal itu, umpan balik negatif dan efeknya (pelemahan gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait umpan balik negatif dan efeknya (pelemahan gangguan untuk dipakai pada bab berikutnya, "Model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil umpan balik negatif dan efeknya (pelemahan gangguan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar contoh loop industri (level tangki, suhu oven, kecepatan motor); Mekanisme contoh loop industri (level tangki, suhu oven, kecepatan motor) langkah demi langkah; Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor); Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Pada akhir subbab, pembaca sanggup membedakan contoh loop industri (level tangki dari suhu oven dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok hubungan dasar contoh loop industri (level tangki pada subbab ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh loop industri (level tangki, suhu oven, kecepatan motor) dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh loop industri (level tangki, suhu oven, kecepatan motor) bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) diambil kasus yang memuat contoh loop industri (level tangki, lalu contoh loop industri (level tangki, suhu oven, kecepatan motor) dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh loop industri (level tangki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh loop industri (level tangki, suhu oven, kecepatan motor) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab berikutnya ("Mekanisme contoh loop industri (level tangki, suhu oven, kecepatan motor) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh loop industri (level tangki, suhu oven, kecepatan motor) meletakkan bekal bagi seluruh rangkaian model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Ke depan, hasilnya diteruskan ke "Mekanisme contoh loop industri (level tangki, suhu oven, kecepatan motor) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh loop industri (level tangki, suhu oven, kecepatan motor), kekeliruan khas pembaca adalah tertukar antara contoh loop industri (level tangki dan suhu oven, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme contoh loop industri (level tangki, suhu oven, kecepatan motor) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh loop industri (level tangki dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh loop industri (level tangki, suhu oven, kecepatan motor) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh loop industri (level tangki, suhu oven, kecepatan motor) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh loop industri (level tangki dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada contoh loop industri (level tangki, suhu oven, kecepatan motor), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh loop industri (level tangki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh loop industri (level tangki, suhu oven, kecepatan motor) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh loop industri (level tangki, suhu oven, kecepatan motor) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh loop industri (level tangki pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh loop industri (level tangki, suhu oven, kecepatan motor) dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (contoh loop industri (level tangki; suhu oven; kecepatan motor)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh loop industri (level tangki, suhu oven, kecepatan motor) bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) diambil kasus yang memuat contoh loop industri (level tangki, lalu contoh loop industri (level tangki, suhu oven, kecepatan motor) dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh loop industri (level tangki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh loop industri (level tangki, suhu oven, kecepatan motor) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab sebelumnya ("Mekanisme contoh loop industri (level tangki, suhu oven, kecepatan motor) langkah demi langkah") dan subbab berikutnya ("Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme contoh loop industri (level tangki, suhu oven, kecepatan motor) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh loop industri (level tangki tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh loop industri (level tangki dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh loop industri (level tangki, suhu oven, kecepatan motor) dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh loop industri (level tangki, suhu oven, kecepatan motor) bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) diambil kasus yang memuat contoh loop industri (level tangki, lalu contoh loop industri (level tangki, suhu oven, kecepatan motor) dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh loop industri (level tangki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh loop industri (level tangki, suhu oven, kecepatan motor) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh loop industri (level tangki, suhu oven, kecepatan motor), kekeliruan khas pembaca adalah tertukar antara contoh loop industri (level tangki dan suhu oven, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh loop industri (level tangki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok kegagalan model contoh loop industri (level tangki pada subbab ini</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh loop industri (level tangki, suhu oven, kecepatan motor) diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh loop industri (level tangki, suhu oven, kecepatan motor) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh loop industri (level tangki dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada contoh loop industri (level tangki, suhu oven, kecepatan motor), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh loop industri (level tangki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh loop industri (level tangki, suhu oven, kecepatan motor) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab sebelumnya ("Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan contoh loop industri (level tangki, suhu oven, kecepatan motor) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan contoh loop industri (level tangki, suhu oven, kecepatan motor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh loop industri (level tangki, suhu oven, kecepatan motor) secara tepat dalam rangkaian model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh loop industri (level tangki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan contoh loop industri (level tangki dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor)</li>
    <li>Pokok suhu oven pada subbab ini</li>
    <li>Pokok kecepatan motor) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — contoh loop industri (level tangki; suhu oven; kecepatan motor) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh loop industri (level tangki, suhu oven, kecepatan motor) diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh loop industri (level tangki, suhu oven, kecepatan motor) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh loop industri (level tangki dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada contoh loop industri (level tangki, suhu oven, kecepatan motor), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh loop industri (level tangki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh loop industri (level tangki, suhu oven, kecepatan motor) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model contoh loop industri (level tangki, suhu oven, kecepatan motor)" sebagai bekal masuk; tanpa bekal itu, contoh loop industri (level tangki, suhu oven, kecepatan motor) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh loop industri (level tangki, suhu oven, kecepatan motor) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh loop industri (level tangki, suhu oven, kecepatan motor) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk contoh loop industri (level tangki, suhu oven, kecepatan motor). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme signal-flow graph pengantar (aturan Mason sekilas) langkah demi langkah; Bukti, data, dan contoh pendukung signal-flow graph pengantar (aturan Mason sekilas); Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata; Sejarah singkat pemahaman tentang signal-flow graph pengantar (aturan Mason sekilas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme signal-flow graph pengantar (aturan Mason sekilas) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil signal-flow graph pengantar (aturan Mason sekilas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme signal-flow graph pengantar (aturan Mason sekilas) langkah demi langkah dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah signal-flow graph pengantar (aturan Mason sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (signal-flow graph pengantar (aturan Mason sekilas)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks signal-flow graph pengantar (aturan Mason sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) yang memuat signal-flow graph pengantar (aturan Mason sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada signal-flow graph pengantar (aturan Mason sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada signal-flow graph pengantar (aturan Mason sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, signal-flow graph pengantar (aturan Mason sekilas) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada signal-flow graph pengantar (aturan Mason sekilas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Pada akhir subbab, pembaca sanggup membedakan signal-flow graph pengantar (aturan Mason sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung signal-flow graph pengantar (aturan Mason sekilas) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: signal-flow graph pengantar (aturan Mason sekilas) dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (signal-flow graph pengantar (aturan Mason sekilas)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada signal-flow graph pengantar (aturan Mason sekilas) bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal signal-flow graph pengantar (aturan Mason sekilas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) diambil kasus yang memuat signal-flow graph pengantar (aturan Mason sekilas), lalu signal-flow graph pengantar (aturan Mason sekilas) dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data signal-flow graph pengantar (aturan Mason sekilas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga signal-flow graph pengantar (aturan Mason sekilas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab sebelumnya ("Mekanisme signal-flow graph pengantar (aturan Mason sekilas) langkah demi langkah") dan subbab berikutnya ("Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme signal-flow graph pengantar (aturan Mason sekilas) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil signal-flow graph pengantar (aturan Mason sekilas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah signal-flow graph pengantar (aturan Mason sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (signal-flow graph pengantar (aturan Mason sekilas)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks signal-flow graph pengantar (aturan Mason sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) yang memuat signal-flow graph pengantar (aturan Mason sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada signal-flow graph pengantar (aturan Mason sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada signal-flow graph pengantar (aturan Mason sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung signal-flow graph pengantar (aturan Mason sekilas)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung signal-flow graph pengantar (aturan Mason sekilas)" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada signal-flow graph pengantar (aturan Mason sekilas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Pada akhir subbab, pembaca sanggup membedakan signal-flow graph pengantar (aturan Mason sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang signal-flow graph pengantar (aturan Mason sekilas) dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah signal-flow graph pengantar (aturan Mason sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — signal-flow graph pengantar (aturan Mason sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks signal-flow graph pengantar (aturan Mason sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) yang memuat signal-flow graph pengantar (aturan Mason sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada signal-flow graph pengantar (aturan Mason sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada signal-flow graph pengantar (aturan Mason sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada signal-flow graph pengantar (aturan Mason sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab sebelumnya ("Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan signal-flow graph pengantar (aturan Mason sekilas) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil signal-flow graph pengantar (aturan Mason sekilas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas) dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti signal-flow graph pengantar (aturan Mason sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — signal-flow graph pengantar (aturan Mason sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur signal-flow graph pengantar (aturan Mason sekilas) diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi signal-flow graph pengantar (aturan Mason sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus signal-flow graph pengantar (aturan Mason sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada signal-flow graph pengantar (aturan Mason sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data signal-flow graph pengantar (aturan Mason sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang signal-flow graph pengantar (aturan Mason sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang signal-flow graph pengantar (aturan Mason sekilas)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang signal-flow graph pengantar (aturan Mason sekilas)" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil signal-flow graph pengantar (aturan Mason sekilas) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada signal-flow graph pengantar (aturan Mason sekilas) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Pada akhir subbab, pembaca sanggup membedakan signal-flow graph pengantar (aturan Mason sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam signal-flow graph pengantar (aturan Mason sekilas) dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: signal-flow graph pengantar (aturan Mason sekilas) dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (signal-flow graph pengantar (aturan Mason sekilas)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada signal-flow graph pengantar (aturan Mason sekilas) bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal signal-flow graph pengantar (aturan Mason sekilas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) diambil kasus yang memuat signal-flow graph pengantar (aturan Mason sekilas), lalu signal-flow graph pengantar (aturan Mason sekilas) dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data signal-flow graph pengantar (aturan Mason sekilas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga signal-flow graph pengantar (aturan Mason sekilas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)") dan subbab berikutnya ("Sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan signal-flow graph pengantar (aturan Mason sekilas)" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signal-flow graph pengantar (aturan Mason sekilas) secara tepat dalam rangkaian besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok signal-flow graph pengantar (aturan Mason sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai signal-flow graph pengantar (aturan Mason sekilas) dalam besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas)</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: signal-flow graph pengantar (aturan Mason sekilas) dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — signal-flow graph pengantar (aturan Mason sekilas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada signal-flow graph pengantar (aturan Mason sekilas) bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal signal-flow graph pengantar (aturan Mason sekilas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) diambil kasus yang memuat signal-flow graph pengantar (aturan Mason sekilas), lalu signal-flow graph pengantar (aturan Mason sekilas) dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data signal-flow graph pengantar (aturan Mason sekilas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga signal-flow graph pengantar (aturan Mason sekilas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam signal-flow graph pengantar (aturan Mason sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam signal-flow graph pengantar (aturan Mason sekilas)" sebagai bekal masuk; tanpa bekal itu, signal-flow graph pengantar (aturan Mason sekilas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada signal-flow graph pengantar (aturan Mason sekilas) dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Teori Sistem Kendali. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
