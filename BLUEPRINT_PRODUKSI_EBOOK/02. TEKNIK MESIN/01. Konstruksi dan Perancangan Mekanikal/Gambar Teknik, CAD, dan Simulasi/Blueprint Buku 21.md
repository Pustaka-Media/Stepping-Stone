<h1>Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Desain berbasis fitur (feature-based modeling) dengan perangkat lunak netral (SolidWorks, Inventor, Fusion 360, FreeCAD): sketch 2D ter-constraint (geometris dan dimensi), fitur padat (extrude, revolve, sweep, loft), pattern dan mirror, design intent dan urutan fitur, revisi model. sketsa 2D ter-constraint (geometris dan dimensi); fitur padat: extrude, revolve, sweep, dan loft; pattern dan mirror; design intent dan urutan fitur; revisi model dan konfigurasi part; library part dan pembuatan drawing dasar dari model; keterkaitan dengan perakitan digital (Buku 22 (Konstruksi dan Perancangan Mekanikal)) dan CAE (Buku 23 (Konstruksi dan Perancangan Mekanikal)). TIDAK membahas pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak).</p>

<details>
<summary><h2>Bab 1: Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik; Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik; Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik; Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain Berbasis Fitur dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk desain Berbasis Fitur</li>
    <li>Pokok pohon Riwayat (Feature Tree) Model Parametrik pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan rentang masukan tempat persamaan tetap berlaku</li>
    <li>Data kunci: asumsi beban statis ekivalen, koefisien gesek permukaan kontak, asumsi beban statis ekivalen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — desain Berbasis Fitur; pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus desain Berbasis Fitur dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data desain Berbasis Fitur yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya meletakkan bekal bagi seluruh rangkaian desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Ke depan, hasilnya diteruskan ke "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain Berbasis Fitur dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk desain Berbasis Fitur</li>
    <li>Pokok pohon Riwayat (Feature Tree) Model Parametrik pada subbab ini</li>
    <li>Kegiatan pokok: menutup hitungan dengan ukuran terpilih siap gambar kerja</li>
    <li>Data kunci: pemilihan ukuran awal dari tabel, pembulatan ukuran ke standar, pembulatan ukuran ke standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — desain Berbasis Fitur; pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus desain Berbasis Fitur dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data desain Berbasis Fitur yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain Berbasis Fitur dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk desain Berbasis Fitur</li>
    <li>Pokok pohon Riwayat (Feature Tree) Model Parametrik pada subbab ini</li>
    <li>Kegiatan pokok: membaca kurva tanpa meneruskan keluar rentang datanya</li>
    <li>Data kunci: skala sumbu grafik, pembulatan ke arah aman, interpolasi antarbaris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — desain Berbasis Fitur; pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel; grafik Standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik yang memuat desain Berbasis Fitur: diketahui dan ditanyakan ditulis lebih dulu, pakem frame kontrol fitur: simbol, nilai toleransi, datum diterapkan pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain Berbasis Fitur diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai desain Berbasis Fitur — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk desain Berbasis Fitur</li>
    <li>Pokok pohon Riwayat (Feature Tree) Model Parametrik pada subbab ini</li>
    <li>Kegiatan pokok: merekam kriteria penentu, nilai kerja, dan margin tersisa</li>
    <li>Data kunci: batas suhu operasi, faktor keamanan beban tak pasti, batas suhu operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (desain Berbasis Fitur; pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik diambil kasus yang memuat desain Berbasis Fitur, lalu desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain Berbasis Fitur dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik dengan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain Berbasis Fitur tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk desain Berbasis Fitur</li>
    <li>Pokok pohon Riwayat (Feature Tree) Model Parametrik pada subbab ini</li>
    <li>Kegiatan pokok: melampirkan pola kegagalan tipikal untuk pengenalan lapangan</li>
    <li>Data kunci: keausan berlebih, umur pakai tersisa, pola kegagalan tipikal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — desain Berbasis Fitur; pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus desain Berbasis Fitur dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data desain Berbasis Fitur yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik untuk dipakai pada bab berikutnya, "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil desain Berbasis Fitur dan Pohon Riwayat (Feature Tree) Model Parametrik: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris; Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris; Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris; Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sketsa 2D Terikat Kendala Geometris: Sejajar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk sketsa 2D Terikat Kendala Geometris: Sejajar</li>
    <li>Pokok tegak pada subbab ini</li>
    <li>Pokok dan Konsentris pada subbab ini</li>
    <li>Kegiatan pokok: mencatat penolakan beserta angka pelanggarannya</li>
    <li>Data kunci: syarat diterima atau ditolak, batas defleksi fungsional, batas suhu operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — sketsa 2D Terikat Kendala Geometris: Sejajar; tegak; dan Konsentris: Kriteria Batas Aman — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sketsa 2D Terikat Kendala Geometris: Sejajar dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sketsa 2D Terikat Kendala Geometris: Sejajar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya meletakkan bekal bagi seluruh rangkaian sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Ke depan, hasilnya diteruskan ke "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sketsa 2D Terikat Kendala Geometris: Sejajar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk sketsa 2D Terikat Kendala Geometris: Sejajar</li>
    <li>Pokok tegak pada subbab ini</li>
    <li>Pokok dan Konsentris pada subbab ini</li>
    <li>Kegiatan pokok: mengurutkan penyebab lapangan dari yang termudah diperiksa</li>
    <li>Data kunci: bunyi tidak normal, deformasi permanen, pitting atau skor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Unsur istilah yang menyusunnya (sketsa 2D Terikat Kendala Geometris: Sejajar; tegak; dan Konsentris: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris diambil kasus yang memuat sketsa 2D Terikat Kendala Geometris: Sejajar, lalu sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sketsa 2D Terikat Kendala Geometris: Sejajar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris dengan pakem kernel ACIS dan Parasolid menopang model CAD padat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Pada akhir subbab, pembaca sanggup membedakan sketsa 2D Terikat Kendala Geometris: Sejajar dari tegak dan memilih pendekatan yang tepat untuk masing-masing di dalam sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk sketsa 2D Terikat Kendala Geometris: Sejajar</li>
    <li>Pokok tegak pada subbab ini</li>
    <li>Pokok dan Konsentris pada subbab ini</li>
    <li>Kegiatan pokok: mencatat syarat pelumasan awal dan perkakas pemasangannya</li>
    <li>Data kunci: syarat pelumasan awal, alternatif merek setara, batas putaran katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — sketsa 2D Terikat Kendala Geometris: Sejajar; tegak; dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris diambil kasus yang memuat sketsa 2D Terikat Kendala Geometris: Sejajar, lalu sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sketsa 2D Terikat Kendala Geometris: Sejajar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris dengan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sketsa 2D Terikat Kendala Geometris: Sejajar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk sketsa 2D Terikat Kendala Geometris: Sejajar</li>
    <li>Pokok tegak pada subbab ini</li>
    <li>Pokok dan Konsentris pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan kedua hasil bertemu dalam sebaran data masukan</li>
    <li>Data kunci: pembanding dua kriteria, nama pemeriksa dan tanggal, sumber selisih utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Unsur istilah yang menyusunnya (sketsa 2D Terikat Kendala Geometris: Sejajar; tegak; dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis toleransi memakai DoE dan studi sensitivitas FEA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris yang memuat sketsa 2D Terikat Kendala Geometris: Sejajar: diketahui dan ditanyakan ditulis lebih dulu, pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori diterapkan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sketsa 2D Terikat Kendala Geometris: Sejajar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem kernel ACIS dan Parasolid menopang model CAD padat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (analisis toleransi memakai DoE dan studi sensitivitas FEA); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sketsa 2D Terikat Kendala Geometris: Sejajar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk sketsa 2D Terikat Kendala Geometris: Sejajar</li>
    <li>Pokok tegak pada subbab ini</li>
    <li>Pokok dan Konsentris pada subbab ini</li>
    <li>Kegiatan pokok: merekam penyebab kesalahan berulang untuk pelatihan berikutnya</li>
    <li>Data kunci: tanda tegangan terbalik, arah beban terbalik, daftar periksa satu halaman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Unsur istilah yang menyusunnya (sketsa 2D Terikat Kendala Geometris: Sejajar; tegak; dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris yang memuat sketsa 2D Terikat Kendala Geometris: Sejajar: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sketsa 2D Terikat Kendala Geometris: Sejajar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (GD&amp;T: 14 karakteristik geometrik dalam 5 kategori); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sketsa 2D Terikat Kendala Geometris: Sejajar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk sketsa 2D Terikat Kendala Geometris: Sejajar</li>
    <li>Pokok tegak pada subbab ini</li>
    <li>Pokok dan Konsentris pada subbab ini</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: syarat pembatal keputusan, perbandingan antar-kandidat, syarat pembatal keputusan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (sketsa 2D Terikat Kendala Geometris: Sejajar; tegak; dan Konsentris: Keputusan Desain Akhir) diurai lebih dulu, sebab kekeliruan pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sketsa 2D Terikat Kendala Geometris: Sejajar dari awal sampai akhir: rumusan soal, penerapan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA pada sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sketsa 2D Terikat Kendala Geometris: Sejajar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris untuk dipakai pada bab berikutnya, "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frame kontrol fitur: simbol, nilai toleransi, datum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sketsa 2D Terikat Kendala Geometris: Sejajar, Tegak, dan Konsentris: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala; Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala; Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala; Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendala Dimensi Sketsa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk kendala Dimensi Sketsa</li>
    <li>Pokok status Kurang pada subbab ini</li>
    <li>Pokok serta Kelebihan Kendala pada subbab ini</li>
    <li>Kegiatan pokok: menahan hasil yang menyimpang jauh dari perkiraan kasar</li>
    <li>Data kunci: kondisi batas idealisasi, pemeriksaan orde besaran, rumus perkiraan kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Istilah penyusunnya — kendala Dimensi Sketsa; status Kurang; serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendala Dimensi Sketsa dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendala Dimensi Sketsa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan meletakkan bekal bagi seluruh rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Ke depan, hasilnya diteruskan ke "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frame kontrol fitur: simbol, nilai toleransi, datum, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendala Dimensi Sketsa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk kendala Dimensi Sketsa</li>
    <li>Pokok status Kurang pada subbab ini</li>
    <li>Pokok serta Kelebihan Kendala pada subbab ini</li>
    <li>Kegiatan pokok: memisahkan kesalahan baca alat ukur dari kesalahan baca tabel</li>
    <li>Data kunci: arah beban terbalik, koreksi setempat yang sah, pembacaan alat ukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Istilah penyusunnya — kendala Dimensi Sketsa; status Kurang; serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendala Dimensi Sketsa dari awal sampai akhir: rumusan soal, penerapan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendala Dimensi Sketsa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frame kontrol fitur: simbol, nilai toleransi, datum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendala Dimensi Sketsa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk kendala Dimensi Sketsa</li>
    <li>Pokok status Kurang pada subbab ini</li>
    <li>Pokok serta Kelebihan Kendala pada subbab ini</li>
    <li>Kegiatan pokok: menutup keputusan dengan tanggal dan pemberi persetujuannya</li>
    <li>Data kunci: rekaman alasan teknis, tanggal serta pemberi persetujuan, margin keamanan terpilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Unsur istilah yang menyusunnya (kendala Dimensi Sketsa; status Kurang; serta Kelebihan Kendala: Keputusan Desain Akhir) diurai lebih dulu, sebab kekeliruan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendala Dimensi Sketsa dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendala Dimensi Sketsa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Pada akhir subbab, pembaca sanggup membedakan kendala Dimensi Sketsa dari status Kurang dan memilih pendekatan yang tepat untuk masing-masing di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk kendala Dimensi Sketsa</li>
    <li>Pokok status Kurang pada subbab ini</li>
    <li>Pokok serta Kelebihan Kendala pada subbab ini</li>
    <li>Kegiatan pokok: menyusun tabel notasi bab beserta satuannya</li>
    <li>Data kunci: jari-jari fillet (mm), diameter nominal (mm), jari-jari fillet (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Istilah penyusunnya — kendala Dimensi Sketsa; status Kurang; serta Kelebihan Kendala: Notasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala yang memuat kendala Dimensi Sketsa: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendala Dimensi Sketsa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendala Dimensi Sketsa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk kendala Dimensi Sketsa</li>
    <li>Pokok status Kurang pada subbab ini</li>
    <li>Pokok serta Kelebihan Kendala pada subbab ini</li>
    <li>Kegiatan pokok: membedakan bentuk sederhana awal dan bentuk lengkap akhir</li>
    <li>Data kunci: kondisi tumpuan ujung, sifat material pada suhu kerja, sifat material pada suhu kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Unsur istilah yang menyusunnya (kendala Dimensi Sketsa; status Kurang; serta Kelebihan Kendala: Persamaan Kerja) diurai lebih dulu, sebab kekeliruan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala yang memuat kendala Dimensi Sketsa: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendala Dimensi Sketsa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Pada akhir subbab, pembaca sanggup membedakan kendala Dimensi Sketsa dari status Kurang dan memilih pendekatan yang tepat untuk masing-masing di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk kendala Dimensi Sketsa</li>
    <li>Pokok status Kurang pada subbab ini</li>
    <li>Pokok serta Kelebihan Kendala pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: data beban dan putaran, pemeriksaan tegangan yang terjadi, pembulatan ukuran ke standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Istilah penyusunnya — kendala Dimensi Sketsa; status Kurang; serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendala Dimensi Sketsa dari awal sampai akhir: rumusan soal, penerapan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendala Dimensi Sketsa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frame kontrol fitur: simbol, nilai toleransi, datum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kernel ACIS dan Parasolid menopang model CAD padat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendala Dimensi Sketsa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk kendala Dimensi Sketsa</li>
    <li>Pokok status Kurang pada subbab ini</li>
    <li>Pokok serta Kelebihan Kendala pada subbab ini</li>
    <li>Kegiatan pokok: memindahkan satuan kepala kolom ke lembar hitung</li>
    <li>Data kunci: catatan kaki tabel, kolom putaran atau ukuran, skala sumbu grafik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Unsur istilah yang menyusunnya (kendala Dimensi Sketsa; status Kurang; serta Kelebihan Kendala: Pembacaan Tabel) diurai lebih dulu, sebab kekeliruan pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: analisis toleransi memakai DoE dan studi sensitivitas FEA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendala Dimensi Sketsa dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendala Dimensi Sketsa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala untuk dipakai pada bab berikutnya, "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendala Dimensi Sketsa dan Status Kurang, Pas, serta Kelebihan Kendala: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Fitur Padat Extrude dan Revolve dari Sketsa Tertutup</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui fitur Padat Extrude dan Revolve dari Sketsa Tertutup; Fitur Padat Extrude dan Revolve dari Sketsa Tertutup; Fitur Padat Extrude dan Revolve dari Sketsa Tertutup; Fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fitur Padat Extrude — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk fitur Padat Extrude</li>
    <li>Pokok revolve dari Sketsa Tertutup pada subbab ini</li>
    <li>Kegiatan pokok: membetulkan lambang yang tertukar sebelum hitungan dimulai</li>
    <li>Data kunci: modul atau diametral pitch, torsi terpasang (N·m), torsi terpasang (N·m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — fitur Padat Extrude; revolve dari Sketsa Tertutup: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fitur Padat Extrude dan Revolve dari Sketsa Tertutup yang memuat fitur Padat Extrude: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fitur Padat Extrude diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya meletakkan bekal bagi seluruh rangkaian fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Ke depan, hasilnya diteruskan ke "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fitur Padat Extrude tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk fitur Padat Extrude</li>
    <li>Pokok revolve dari Sketsa Tertutup pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan rentang masukan tempat persamaan tetap berlaku</li>
    <li>Data kunci: asumsi beban statis ekivalen, beban kerja terukur, pengaruh beban kejut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — frame kontrol fitur: simbol, nilai toleransi, datum. Unsur istilah yang menyusunnya (fitur Padat Extrude; revolve dari Sketsa Tertutup: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: kernel ACIS dan Parasolid menopang model CAD padat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fitur Padat Extrude dan Revolve dari Sketsa Tertutup diambil kasus yang memuat fitur Padat Extrude, lalu fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fitur Padat Extrude dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan fitur Padat Extrude dan Revolve dari Sketsa Tertutup dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Pada akhir subbab, pembaca sanggup membedakan fitur Padat Extrude dari revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah dan memilih pendekatan yang tepat untuk masing-masing di dalam fitur Padat Extrude dan Revolve dari Sketsa Tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk fitur Padat Extrude</li>
    <li>Pokok revolve dari Sketsa Tertutup pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: pembulatan ukuran ke standar, data beban dan putaran, pemeriksaan tegangan yang terjadi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Pembaca dikenalkan pada kosakata pokoknya — fitur Padat Extrude; revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fitur Padat Extrude dan Revolve dari Sketsa Tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fitur Padat Extrude dan Revolve dari Sketsa Tertutup yang memuat fitur Padat Extrude: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fitur Padat Extrude diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fitur Padat Extrude dan Revolve dari Sketsa Tertutup hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frame kontrol fitur: simbol, nilai toleransi, datum); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fitur Padat Extrude tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk fitur Padat Extrude</li>
    <li>Pokok revolve dari Sketsa Tertutup pada subbab ini</li>
    <li>Kegiatan pokok: mencantumkan edisi standar dan nomor tabel yang dipakai</li>
    <li>Data kunci: pembulatan ke arah aman, baris beban terdekat, catatan kaki tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Unsur istilah yang menyusunnya (fitur Padat Extrude; revolve dari Sketsa Tertutup: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fitur Padat Extrude dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fitur Padat Extrude yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Pada akhir subbab, pembaca sanggup membedakan fitur Padat Extrude dari revolve dari Sketsa Tertutup: Kriteria Batas Aman dan memilih pendekatan yang tepat untuk masing-masing di dalam fitur Padat Extrude dan Revolve dari Sketsa Tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk fitur Padat Extrude</li>
    <li>Pokok revolve dari Sketsa Tertutup pada subbab ini</li>
    <li>Kegiatan pokok: merekam kriteria penentu, nilai kerja, dan margin tersisa</li>
    <li>Data kunci: tegangan kerja terbesar, syarat diterima atau ditolak, syarat diterima atau ditolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — fitur Padat Extrude; revolve dari Sketsa Tertutup: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fitur Padat Extrude dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fitur Padat Extrude yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk fitur Padat Extrude dan Revolve dari Sketsa Tertutup. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fitur Padat Extrude dan Revolve dari Sketsa Tertutup untuk dipakai pada bab berikutnya, "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fitur Padat Extrude dan Revolve dari Sketsa Tertutup: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah; Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah; Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah; Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Pada akhir subbab, pembaca sanggup membedakan fitur Sweep dari loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk fitur Sweep</li>
    <li>Pokok loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah pada subbab ini</li>
    <li>Kegiatan pokok: meminta pembacaan ulang oleh pemeriksa kedua</li>
    <li>Data kunci: satuan kepala kolom, pembulatan ke arah aman, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — frame kontrol fitur: simbol, nilai toleransi, datum. Unsur istilah yang menyusunnya (fitur Sweep; loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: MMC, LMC, RFS memodifikasi zona toleransi fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah diambil kasus yang memuat fitur Sweep, lalu fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem analisis toleransi memakai DoE dan studi sensitivitas FEA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fitur Sweep dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar meletakkan bekal bagi seluruh rangkaian fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Ke depan, hasilnya diteruskan ke "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah dengan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fitur Sweep — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk fitur Sweep</li>
    <li>Pokok loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa kriteria kekakuan terpisah dari kriteria kekuatan</li>
    <li>Data kunci: faktor keamanan akibat gagal, pencatatan angka penentu, batas suhu operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Pembaca dikenalkan pada kosakata pokoknya — fitur Sweep; loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman; faktor Keamanannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah yang memuat fitur Sweep: diketahui dan ditanyakan ditulis lebih dulu, pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi diterapkan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fitur Sweep diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem kernel ACIS dan Parasolid menopang model CAD padat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fitur Sweep — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk fitur Sweep</li>
    <li>Pokok loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah pada subbab ini</li>
    <li>Kegiatan pokok: menangani mode tak teramati dengan perhitungan umur</li>
    <li>Data kunci: pitting atau skor, panas berlebih, umur pakai tersisa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Pembaca dikenalkan pada kosakata pokoknya — fitur Sweep; loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah yang memuat fitur Sweep: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fitur Sweep diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fitur Sweep tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk fitur Sweep</li>
    <li>Pokok loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa suaian poros dan rumah menurut katalog</li>
    <li>Data kunci: kelas toleransi komponen, alasan kandidat gugur, perkakas pemasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — fitur Sweep; loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah yang memuat fitur Sweep: diketahui dan ditanyakan ditulis lebih dulu, pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori diterapkan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fitur Sweep diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Pada akhir subbab, pembaca sanggup membedakan fitur Sweep dari loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk fitur Sweep</li>
    <li>Pokok loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: pemeriksaan orde besaran, rumus perkiraan kasar, data ukur lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — fitur Sweep; loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah yang memuat fitur Sweep: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fitur Sweep diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frame kontrol fitur: simbol, nilai toleransi, datum); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah. Pada akhir subbab, pembaca sanggup membedakan fitur Sweep dari loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan memilih pendekatan yang tepat untuk masing-masing di dalam fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk fitur Sweep</li>
    <li>Pokok loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah pada subbab ini</li>
    <li>Kegiatan pokok: membatasi koreksi setempat pada kesalahan yang tidak merambat</li>
    <li>Data kunci: diameter dalam dan luar tertukar, satuan tertukar, pembacaan alat ukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Pembaca dikenalkan pada kosakata pokoknya — fitur Sweep; loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah yang memuat fitur Sweep: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fitur Sweep diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah untuk dipakai pada bab berikutnya, "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fitur Sweep dan Loft Tingkat Pengantar untuk Bentuk Berpenampang Berubah: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frame kontrol fitur: simbol, nilai toleransi, datum); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin; Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin; Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin; Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Pada akhir subbab, pembaca sanggup membedakan fillet dari chamfer dan memilih pendekatan yang tepat untuk masing-masing di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk fillet</li>
    <li>Pokok chamfer pada subbab ini</li>
    <li>Pokok dan Shell pada Model Padat Komponen Mesin pada subbab ini</li>
    <li>Kegiatan pokok: mencatat syarat pelumasan awal dan perkakas pemasangannya</li>
    <li>Data kunci: ketersediaan suku cadang, syarat pelumasan awal, kelas toleransi komponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — fillet; chamfer; dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin diambil kasus yang memuat fillet, lalu fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem analisis toleransi memakai DoE dan studi sensitivitas FEA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fillet dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan meletakkan bekal bagi seluruh rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Ke depan, hasilnya diteruskan ke "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin dengan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fillet dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk fillet</li>
    <li>Pokok chamfer pada subbab ini</li>
    <li>Pokok dan Shell pada Model Padat Komponen Mesin pada subbab ini</li>
    <li>Kegiatan pokok: memperkirakan orde besaran dari hubungan paling kasar</li>
    <li>Data kunci: kondisi batas idealisasi, keputusan terima atau hitung ulang, kondisi batas idealisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (fillet; chamfer; dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis toleransi memakai DoE dan studi sensitivitas FEA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin yang memuat fillet: diketahui dan ditanyakan ditulis lebih dulu, pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi diterapkan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fillet diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frame kontrol fitur: simbol, nilai toleransi, datum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (analisis toleransi memakai DoE dan studi sensitivitas FEA); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Pada akhir subbab, pembaca sanggup membedakan fillet dari chamfer dan memilih pendekatan yang tepat untuk masing-masing di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk fillet</li>
    <li>Pokok chamfer pada subbab ini</li>
    <li>Pokok dan Shell pada Model Padat Komponen Mesin pada subbab ini</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: baris tabel bergeser, arah beban terbalik, baris tabel bergeser</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (fillet; chamfer; dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin yang memuat fillet: diketahui dan ditanyakan ditulis lebih dulu, pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi diterapkan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fillet diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MMC, LMC, RFS memodifikasi zona toleransi fitur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Pada akhir subbab, pembaca sanggup membedakan fillet dari chamfer dan memilih pendekatan yang tepat untuk masing-masing di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk fillet</li>
    <li>Pokok chamfer pada subbab ini</li>
    <li>Pokok dan Shell pada Model Padat Komponen Mesin pada subbab ini</li>
    <li>Kegiatan pokok: mengacu pada kriteria penentu hasil perhitungan</li>
    <li>Data kunci: penentu akhir suku cadang, penentu akhir suku cadang, perbandingan antar-kandidat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — fillet; chamfer; dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin diambil kasus yang memuat fillet, lalu fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fillet dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin dengan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fillet tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk fillet</li>
    <li>Pokok chamfer pada subbab ini</li>
    <li>Pokok dan Shell pada Model Padat Komponen Mesin pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa konsistensi dimensi satuan turunan</li>
    <li>Data kunci: modul atau diametral pitch, kekasaran permukaan Ra (µm), tegangan izin (MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (fillet; chamfer; dan Shell pada Model Padat Komponen Mesin: Notasi) diurai lebih dulu, sebab kekeliruan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin yang memuat fillet: diketahui dan ditanyakan ditulis lebih dulu, pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi diterapkan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fillet diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fillet tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk fillet</li>
    <li>Pokok chamfer pada subbab ini</li>
    <li>Pokok dan Shell pada Model Padat Komponen Mesin pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa dimensi tiap suku sebelum angka dimasukkan</li>
    <li>Data kunci: batas tegangan izin, rentang putaran operasi, rentang putaran operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — fillet; chamfer; dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin diambil kasus yang memuat fillet, lalu fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fillet dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin dengan pakem frame kontrol fitur: simbol, nilai toleransi, datum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Pada akhir subbab, pembaca sanggup membedakan fillet dari chamfer dan memilih pendekatan yang tepat untuk masing-masing di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk fillet</li>
    <li>Pokok chamfer pada subbab ini</li>
    <li>Pokok dan Shell pada Model Padat Komponen Mesin pada subbab ini</li>
    <li>Kegiatan pokok: mengembalikan langkah ke data masukan bila pemeriksaan gagal</li>
    <li>Data kunci: pencatatan hasil antara, data beban dan putaran, data beban dan putaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — fillet; chamfer; dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fillet dari awal sampai akhir: rumusan soal, penerapan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fillet yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin untuk dipakai pada bab berikutnya, "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam fillet, Chamfer, dan Shell pada Model Padat Komponen Mesin. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frame kontrol fitur: simbol, nilai toleransi, datum, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang; Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang; Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang; Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pattern Linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk pattern Linear</li>
    <li>Pokok pattern Lingkaran pada subbab ini</li>
    <li>Pokok dan Mirror Fitur Lubang pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan angka terpilih beserta syarat pembatalnya</li>
    <li>Data kunci: penentu akhir suku cadang, rekaman alasan teknis, syarat pembatal keputusan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — MMC, LMC, RFS memodifikasi zona toleransi fitur. Unsur istilah yang menyusunnya (pattern Linear; pattern Lingkaran; dan Mirror Fitur Lubang: Keputusan Desain Akhir) diurai lebih dulu, sebab kekeliruan pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang diambil kasus yang memuat pattern Linear, lalu pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pattern Linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya meletakkan bekal bagi seluruh rangkaian pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Ke depan, hasilnya diteruskan ke "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang dengan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pattern Linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk pattern Linear</li>
    <li>Pokok pattern Lingkaran pada subbab ini</li>
    <li>Pokok dan Mirror Fitur Lubang pada subbab ini</li>
    <li>Kegiatan pokok: menyusun tabel notasi bab beserta satuannya</li>
    <li>Data kunci: gaya tangensial (N), diameter nominal (mm), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Pembaca dikenalkan pada kosakata pokoknya — pattern Linear; pattern Lingkaran; dan Mirror Fitur Lubang: Notasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pattern Linear dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pattern Linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Pada akhir subbab, pembaca sanggup membedakan pattern Linear dari pattern Lingkaran dan memilih pendekatan yang tepat untuk masing-masing di dalam pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk pattern Linear</li>
    <li>Pokok pattern Lingkaran pada subbab ini</li>
    <li>Pokok dan Mirror Fitur Lubang pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan rentang masukan tempat persamaan tetap berlaku</li>
    <li>Data kunci: asumsi beban statis ekivalen, asumsi beban statis ekivalen, asumsi beban statis ekivalen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Pembaca dikenalkan pada kosakata pokoknya — pattern Linear; pattern Lingkaran; dan Mirror Fitur Lubang: Persamaan Kerja — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang yang memuat pattern Linear: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pattern Linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pattern Linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk pattern Linear</li>
    <li>Pokok pattern Lingkaran pada subbab ini</li>
    <li>Pokok dan Mirror Fitur Lubang pada subbab ini</li>
    <li>Kegiatan pokok: mengumpulkan dan memeriksa kelengkapan data awal</li>
    <li>Data kunci: pembulatan ukuran ke standar, data beban dan putaran, pemeriksaan defleksi atau kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — frame kontrol fitur: simbol, nilai toleransi, datum. Unsur istilah yang menyusunnya (pattern Linear; pattern Lingkaran; dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: MMC, LMC, RFS memodifikasi zona toleransi fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang diambil kasus yang memuat pattern Linear, lalu pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pattern Linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang dengan pakem kernel ACIS dan Parasolid menopang model CAD padat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara pattern Linear dan pattern Lingkaran, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pattern Linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk pattern Linear</li>
    <li>Pokok pattern Lingkaran pada subbab ini</li>
    <li>Pokok dan Mirror Fitur Lubang pada subbab ini</li>
    <li>Kegiatan pokok: meminta pembacaan ulang oleh pemeriksa kedua</li>
    <li>Data kunci: baris beban terdekat, skala sumbu grafik, satuan kepala kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — pattern Linear; pattern Lingkaran; dan Mirror Fitur Lubang: Pembacaan Tabel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pattern Linear dari awal sampai akhir: rumusan soal, penerapan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pattern Linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang untuk dipakai pada bab berikutnya, "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pattern Linear, Pattern Lingkaran, dan Mirror Fitur Lubang: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang; Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang; Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang; Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok design Intent tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk design Intent</li>
    <li>Pokok urutan Fitur agar Model Tahan Diedit Ulang pada subbab ini</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: pemilihan ukuran awal dari tabel, ukuran akhir siap gambar, pemilihan ukuran awal dari tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — design Intent; urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang yang memuat design Intent: diketahui dan ditanyakan ditulis lebih dulu, pakem MMC, LMC, RFS memodifikasi zona toleransi fitur diterapkan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada design Intent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah meletakkan bekal bagi seluruh rangkaian design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Ke depan, hasilnya diteruskan ke "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kernel ACIS dan Parasolid menopang model CAD padat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai design Intent — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk design Intent</li>
    <li>Pokok urutan Fitur agar Model Tahan Diedit Ulang pada subbab ini</li>
    <li>Kegiatan pokok: meminta pembacaan ulang oleh pemeriksa kedua</li>
    <li>Data kunci: skala sumbu grafik, satuan kepala kolom, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — design Intent; urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus design Intent dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data design Intent yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok design Intent tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk design Intent</li>
    <li>Pokok urutan Fitur agar Model Tahan Diedit Ulang pada subbab ini</li>
    <li>Kegiatan pokok: menerima hasil dari kriteria yang paling mengendalikan</li>
    <li>Data kunci: tegangan luluh material, kriteria kekakuan, kriteria kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — design Intent; urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus design Intent dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data design Intent yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah batas aman dan faktor keamanan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok design Intent tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk design Intent</li>
    <li>Pokok urutan Fitur agar Model Tahan Diedit Ulang pada subbab ini</li>
    <li>Kegiatan pokok: menjadwalkan pemeriksaan sebelum tanda awal muncul</li>
    <li>Data kunci: pola kegagalan tipikal, bunyi tidak normal, umur pakai tersisa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — design Intent; urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: kernel ACIS dan Parasolid menopang model CAD padat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang diambil kasus yang memuat design Intent, lalu design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data design Intent dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang dengan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai design Intent — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk design Intent</li>
    <li>Pokok urutan Fitur agar Model Tahan Diedit Ulang pada subbab ini</li>
    <li>Kegiatan pokok: menggugurkan kandidat yang ruang pasangnya tidak terpenuhi</li>
    <li>Data kunci: perkakas pemasangan, perkakas pemasangan, kode seri katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — MMC, LMC, RFS memodifikasi zona toleransi fitur. Unsur istilah yang menyusunnya (design Intent; urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang diambil kasus yang memuat design Intent, lalu design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem kernel ACIS dan Parasolid menopang model CAD padat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data design Intent dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil design Intent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk design Intent</li>
    <li>Pokok urutan Fitur agar Model Tahan Diedit Ulang pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: pemeriksaan orde besaran, data ukur lapangan, pembanding dua kriteria</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Pembaca dikenalkan pada kosakata pokoknya — design Intent; urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang yang memuat design Intent: diketahui dan ditanyakan ditulis lebih dulu, pakem MMC, LMC, RFS memodifikasi zona toleransi fitur diterapkan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada design Intent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang untuk dipakai pada bab berikutnya, "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada design Intent dan Urutan Fitur agar Model Tahan Diedit Ulang: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kernel ACIS dan Parasolid menopang model CAD padat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui revisi Model Parametrik dan Konfigurasi Varian Satu Komponen; Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen; Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen; Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Pada akhir subbab, pembaca sanggup membedakan revisi Model Parametrik dari konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah dan memilih pendekatan yang tepat untuk masing-masing di dalam revisi Model Parametrik dan Konfigurasi Varian Satu Komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk revisi Model Parametrik</li>
    <li>Pokok konfigurasi Varian Satu Komponen pada subbab ini</li>
    <li>Kegiatan pokok: menandai kegagalan berulang sebagai penyebab sistemik</li>
    <li>Data kunci: pitting atau skor, perubahan warna permukaan, keausan berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (revisi Model Parametrik; konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang revisi Model Parametrik dan Konfigurasi Varian Satu Komponen yang memuat revisi Model Parametrik: diketahui dan ditanyakan ditulis lebih dulu, pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori diterapkan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada revisi Model Parametrik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini revisi Model Parametrik dan Konfigurasi Varian Satu Komponen hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah meletakkan bekal bagi seluruh rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Ke depan, hasilnya diteruskan ke "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frame kontrol fitur: simbol, nilai toleransi, datum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok revisi Model Parametrik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk revisi Model Parametrik</li>
    <li>Pokok konfigurasi Varian Satu Komponen pada subbab ini</li>
    <li>Kegiatan pokok: membaca kode katalog dari seri sampai kelas bebannya</li>
    <li>Data kunci: alternatif merek setara, ukuran pasang dan suaian, batas putaran katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — revisi Model Parametrik; konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di revisi Model Parametrik dan Konfigurasi Varian Satu Komponen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi revisi Model Parametrik dan Konfigurasi Varian Satu Komponen diambil kasus yang memuat revisi Model Parametrik, lalu revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem frame kontrol fitur: simbol, nilai toleransi, datum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data revisi Model Parametrik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen dengan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Pada akhir subbab, pembaca sanggup membedakan revisi Model Parametrik dari konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam revisi Model Parametrik dan Konfigurasi Varian Satu Komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk revisi Model Parametrik</li>
    <li>Pokok konfigurasi Varian Satu Komponen pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: data ukur lapangan, pembanding dua kriteria, keputusan terima atau hitung ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (revisi Model Parametrik; konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus revisi Model Parametrik dari awal sampai akhir: rumusan soal, penerapan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data revisi Model Parametrik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil revisi Model Parametrik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk revisi Model Parametrik</li>
    <li>Pokok konfigurasi Varian Satu Komponen pada subbab ini</li>
    <li>Kegiatan pokok: merekam penyebab kesalahan berulang untuk pelatihan berikutnya</li>
    <li>Data kunci: jejak kesalahan pada angka lain, tanda tegangan terbalik, satuan tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — revisi Model Parametrik; konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang revisi Model Parametrik dan Konfigurasi Varian Satu Komponen yang memuat revisi Model Parametrik: diketahui dan ditanyakan ditulis lebih dulu, pakem frame kontrol fitur: simbol, nilai toleransi, datum diterapkan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada revisi Model Parametrik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (GD&amp;T: 14 karakteristik geometrik dalam 5 kategori); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil revisi Model Parametrik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk revisi Model Parametrik</li>
    <li>Pokok konfigurasi Varian Satu Komponen pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan angka terpilih beserta syarat pembatalnya</li>
    <li>Data kunci: penentu akhir suku cadang, alasan kandidat gugur, biaya dan ketersediaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — revisi Model Parametrik; konfigurasi Varian Satu Komponen: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi revisi Model Parametrik dan Konfigurasi Varian Satu Komponen diambil kasus yang memuat revisi Model Parametrik, lalu revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data revisi Model Parametrik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai revisi Model Parametrik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk revisi Model Parametrik</li>
    <li>Pokok konfigurasi Varian Satu Komponen pada subbab ini</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: gaya tangensial (N), kekasaran permukaan Ra (µm), jari-jari fillet (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (revisi Model Parametrik; konfigurasi Varian Satu Komponen: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus revisi Model Parametrik dari awal sampai akhir: rumusan soal, penerapan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data revisi Model Parametrik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada notasi dan satuan untuk revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Pada akhir subbab, pembaca sanggup membedakan revisi Model Parametrik dari konfigurasi Varian Satu Komponen: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam revisi Model Parametrik dan Konfigurasi Varian Satu Komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk revisi Model Parametrik</li>
    <li>Pokok konfigurasi Varian Satu Komponen pada subbab ini</li>
    <li>Kegiatan pokok: mencatat nomor persamaan rujukan pada buku pegangan</li>
    <li>Data kunci: pengaruh beban kejut, asumsi beban statis ekivalen, faktor beban aplikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (revisi Model Parametrik; konfigurasi Varian Satu Komponen: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: MMC, LMC, RFS memodifikasi zona toleransi fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi revisi Model Parametrik dan Konfigurasi Varian Satu Komponen diambil kasus yang memuat revisi Model Parametrik, lalu revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem analisis toleransi memakai DoE dan studi sensitivitas FEA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data revisi Model Parametrik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk revisi Model Parametrik dan Konfigurasi Varian Satu Komponen. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, revisi Model Parametrik dan Konfigurasi Varian Satu Komponen: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal revisi Model Parametrik dan Konfigurasi Varian Satu Komponen untuk dipakai pada bab berikutnya, "Library Part untuk Komponen Baku Berparameter Ukuran". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan revisi Model Parametrik dan Konfigurasi Varian Satu Komponen dengan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Library Part untuk Komponen Baku Berparameter Ukuran</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui library Part untuk Komponen Baku Berparameter Ukuran; Library Part untuk Komponen Baku Berparameter Ukuran; Library Part untuk Komponen Baku Berparameter Ukuran; Library Part untuk Komponen Baku Berparameter Ukuran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian library Part untuk Komponen Baku Berparameter Ukuran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk library Part untuk Komponen Baku Berparameter Ukuran</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: pembacaan alat ukur, pemeriksaan sebelum rakit, daftar periksa satu halaman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Pembaca dikenalkan pada kosakata pokoknya — library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di library Part untuk Komponen Baku Berparameter Ukuran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi library Part untuk Komponen Baku Berparameter Ukuran diambil kasus yang memuat library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini library Part untuk Komponen Baku Berparameter Ukuran hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel meletakkan bekal bagi seluruh rangkaian library Part untuk Komponen Baku Berparameter Ukuran. Ke depan, hasilnya diteruskan ke "Library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan library Part untuk Komponen Baku Berparameter Ukuran dengan pakem kernel ACIS dan Parasolid menopang model CAD padat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian library Part untuk Komponen Baku Berparameter Ukuran. Pada akhir subbab, pembaca sanggup membedakan library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dari alasan Teknisnya dan memilih pendekatan yang tepat untuk masing-masing di dalam library Part untuk Komponen Baku Berparameter Ukuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk library Part untuk Komponen Baku Berparameter Ukuran</li>
    <li>Kegiatan pokok: menetapkan angka terpilih beserta syarat pembatalnya</li>
    <li>Data kunci: angka terpilih untuk gambar kerja, biaya dan ketersediaan, angka terpilih untuk gambar kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: analisis toleransi memakai DoE dan studi sensitivitas FEA. Unsur istilah yang menyusunnya (library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir; alasan Teknisnya) diurai lebih dulu, sebab kekeliruan pada library Part untuk Komponen Baku Berparameter Ukuran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang library Part untuk Komponen Baku Berparameter Ukuran yang memuat library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem MMC, LMC, RFS memodifikasi zona toleransi fitur diterapkan pada library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada library Part untuk Komponen Baku Berparameter Ukuran. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Library Part untuk Komponen Baku Berparameter Ukuran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian library Part untuk Komponen Baku Berparameter Ukuran. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok library Part untuk Komponen Baku Berparameter Ukuran: Notasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk library Part untuk Komponen Baku Berparameter Ukuran</li>
    <li>Kegiatan pokok: memperbarui daftar notasi terhadap buku pegangan rujukan</li>
    <li>Data kunci: kekasaran permukaan Ra (µm), sudut tekan (derajat), torsi terpasang (N·m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — library Part untuk Komponen Baku Berparameter Ukuran: Notasi; simbol; dan Satuannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam library Part untuk Komponen Baku Berparameter Ukuran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus library Part untuk Komponen Baku Berparameter Ukuran: Notasi dari awal sampai akhir: rumusan soal, penerapan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi pada library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data library Part untuk Komponen Baku Berparameter Ukuran: Notasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada library Part untuk Komponen Baku Berparameter Ukuran. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Library Part untuk Komponen Baku Berparameter Ukuran: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem kernel ACIS dan Parasolid menopang model CAD padat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian library Part untuk Komponen Baku Berparameter Ukuran. Pada akhir subbab, pembaca sanggup membedakan library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dari asumsi Pemakaiannya dan memilih pendekatan yang tepat untuk masing-masing di dalam library Part untuk Komponen Baku Berparameter Ukuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk library Part untuk Komponen Baku Berparameter Ukuran</li>
    <li>Kegiatan pokok: mencatat nomor persamaan rujukan pada buku pegangan</li>
    <li>Data kunci: faktor beban aplikasi, sifat material pada suhu kerja, faktor beban aplikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Istilah penyusunnya — library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam library Part untuk Komponen Baku Berparameter Ukuran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada library Part untuk Komponen Baku Berparameter Ukuran. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Library Part untuk Komponen Baku Berparameter Ukuran: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian library Part untuk Komponen Baku Berparameter Ukuran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk library Part untuk Komponen Baku Berparameter Ukuran</li>
    <li>Kegiatan pokok: mengonversi satuan pada awal langkah hitung</li>
    <li>Data kunci: pembulatan ukuran ke standar, pencatatan hasil antara, pemeriksaan tegangan yang terjadi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: analisis toleransi memakai DoE dan studi sensitivitas FEA. Istilah penyusunnya — library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam library Part untuk Komponen Baku Berparameter Ukuran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada library Part untuk Komponen Baku Berparameter Ukuran. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Library Part untuk Komponen Baku Berparameter Ukuran: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal library Part untuk Komponen Baku Berparameter Ukuran untuk dipakai pada bab berikutnya, "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frame kontrol fitur: simbol, nilai toleransi, datum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada library Part untuk Komponen Baku Berparameter Ukuran: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam library Part untuk Komponen Baku Berparameter Ukuran. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya; Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya; Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya; Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembuatan Drawing Dasar dari Model 3D tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk pembuatan Drawing Dasar dari Model 3D</li>
    <li>Pokok tampak Otomatisnya pada subbab ini</li>
    <li>Kegiatan pokok: mencatat nomor persamaan rujukan pada buku pegangan</li>
    <li>Data kunci: faktor beban aplikasi, koefisien gesek permukaan kontak, pengaruh beban kejut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — pembuatan Drawing Dasar dari Model 3D; tampak Otomatisnya: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: analisis toleransi memakai DoE dan studi sensitivitas FEA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembuatan Drawing Dasar dari Model 3D dari awal sampai akhir: rumusan soal, penerapan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembuatan Drawing Dasar dari Model 3D yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya meletakkan bekal bagi seluruh rangkaian pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Ke depan, hasilnya diteruskan ke "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembuatan Drawing Dasar dari Model 3D dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk pembuatan Drawing Dasar dari Model 3D</li>
    <li>Pokok tampak Otomatisnya pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa hasil antara pada tiap pemberhentian langkah</li>
    <li>Data kunci: pemeriksaan satuan tiap langkah, pemeriksaan tegangan yang terjadi, data beban dan putaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (pembuatan Drawing Dasar dari Model 3D; tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembuatan Drawing Dasar dari Model 3D dari awal sampai akhir: rumusan soal, penerapan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembuatan Drawing Dasar dari Model 3D yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembuatan Drawing Dasar dari Model 3D tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk pembuatan Drawing Dasar dari Model 3D</li>
    <li>Pokok tampak Otomatisnya pada subbab ini</li>
    <li>Kegiatan pokok: membulatkan hasil bacaan ke arah yang aman</li>
    <li>Data kunci: nomor tabel dan edisi standar, nomor tabel dan edisi standar, nomor tabel dan edisi standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — pembuatan Drawing Dasar dari Model 3D; tampak Otomatisnya: Pembacaan Tabel; grafik Standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya yang memuat pembuatan Drawing Dasar dari Model 3D: diketahui dan ditanyakan ditulis lebih dulu, pakem MMC, LMC, RFS memodifikasi zona toleransi fitur diterapkan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembuatan Drawing Dasar dari Model 3D diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembuatan Drawing Dasar dari Model 3D tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk pembuatan Drawing Dasar dari Model 3D</li>
    <li>Pokok tampak Otomatisnya pada subbab ini</li>
    <li>Kegiatan pokok: mencatat penolakan beserta angka pelanggarannya</li>
    <li>Data kunci: batas defleksi fungsional, kriteria kekakuan, syarat diterima atau ditolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — pembuatan Drawing Dasar dari Model 3D; tampak Otomatisnya: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya yang memuat pembuatan Drawing Dasar dari Model 3D: diketahui dan ditanyakan ditulis lebih dulu, pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi diterapkan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembuatan Drawing Dasar dari Model 3D diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembuatan Drawing Dasar dari Model 3D dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk pembuatan Drawing Dasar dari Model 3D</li>
    <li>Pokok tampak Otomatisnya pada subbab ini</li>
    <li>Kegiatan pokok: melampirkan pola kegagalan tipikal untuk pengenalan lapangan</li>
    <li>Data kunci: keausan berlebih, jadwal pemeriksaan berkala, keausan berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (pembuatan Drawing Dasar dari Model 3D; tampak Otomatisnya: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: analisis toleransi memakai DoE dan studi sensitivitas FEA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembuatan Drawing Dasar dari Model 3D dari awal sampai akhir: rumusan soal, penerapan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembuatan Drawing Dasar dari Model 3D yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pembuatan Drawing Dasar dari Model 3D — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk pembuatan Drawing Dasar dari Model 3D</li>
    <li>Pokok tampak Otomatisnya pada subbab ini</li>
    <li>Kegiatan pokok: menulis daftar kandidat gugur beserta alasan teknisnya</li>
    <li>Data kunci: ketersediaan suku cadang, alternatif merek setara, batas putaran katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — pembuatan Drawing Dasar dari Model 3D; tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya diambil kasus yang memuat pembuatan Drawing Dasar dari Model 3D, lalu pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembuatan Drawing Dasar dari Model 3D dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya untuk dipakai pada bab berikutnya, "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pembuatan Drawing Dasar dari Model 3D dan Tampak Otomatisnya dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi; Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi; Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi; Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Sketsa Terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk kesalahan Sketsa Terbuka</li>
    <li>Pokok fitur Gagal Bangun yang Lazim Terjadi pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa kriteria kekakuan terpisah dari kriteria kekuatan</li>
    <li>Data kunci: tegangan kerja terbesar, faktor keamanan akibat gagal, kriteria kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Unsur istilah yang menyusunnya (kesalahan Sketsa Terbuka; fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi yang memuat kesalahan Sketsa Terbuka: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kesalahan Sketsa Terbuka diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya meletakkan bekal bagi seluruh rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Ke depan, hasilnya diteruskan ke "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Sketsa Terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk kesalahan Sketsa Terbuka</li>
    <li>Pokok fitur Gagal Bangun yang Lazim Terjadi pada subbab ini</li>
    <li>Kegiatan pokok: menangani mode tak teramati dengan perhitungan umur</li>
    <li>Data kunci: retak permukaan, pitting atau skor, deformasi permanen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Pembaca dikenalkan pada kosakata pokoknya — kesalahan Sketsa Terbuka; fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Sketsa Terbuka dari awal sampai akhir: rumusan soal, penerapan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Sketsa Terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem kernel ACIS dan Parasolid menopang model CAD padat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kesalahan Sketsa Terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk kesalahan Sketsa Terbuka</li>
    <li>Pokok fitur Gagal Bangun yang Lazim Terjadi pada subbab ini</li>
    <li>Kegiatan pokok: mencatat syarat pelumasan awal dan perkakas pemasangannya</li>
    <li>Data kunci: ukuran pasang dan suaian, alternatif merek setara, kapasitas beban dinamis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — kesalahan Sketsa Terbuka; fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi diambil kasus yang memuat kesalahan Sketsa Terbuka, lalu kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kesalahan Sketsa Terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kesalahan Sketsa Terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk kesalahan Sketsa Terbuka</li>
    <li>Pokok fitur Gagal Bangun yang Lazim Terjadi pada subbab ini</li>
    <li>Kegiatan pokok: mencatat angka pembanding, tanggal, dan nama pemeriksa</li>
    <li>Data kunci: sumber selisih utama, pemeriksaan orde besaran, pemeriksaan orde besaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — frame kontrol fitur: simbol, nilai toleransi, datum. Unsur istilah yang menyusunnya (kesalahan Sketsa Terbuka; fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: MMC, LMC, RFS memodifikasi zona toleransi fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi diambil kasus yang memuat kesalahan Sketsa Terbuka, lalu kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem kernel ACIS dan Parasolid menopang model CAD padat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kesalahan Sketsa Terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara kesalahan Sketsa Terbuka dan fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Pada akhir subbab, pembaca sanggup membedakan kesalahan Sketsa Terbuka dari fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk kesalahan Sketsa Terbuka</li>
    <li>Pokok fitur Gagal Bangun yang Lazim Terjadi pada subbab ini</li>
    <li>Kegiatan pokok: membatasi koreksi setempat pada kesalahan yang tidak merambat</li>
    <li>Data kunci: satuan tertukar, tanda tegangan terbalik, arah beban terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Unsur istilah yang menyusunnya (kesalahan Sketsa Terbuka; fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Sketsa Terbuka dari awal sampai akhir: rumusan soal, penerapan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Sketsa Terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frame kontrol fitur: simbol, nilai toleransi, datum, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Sketsa Terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk kesalahan Sketsa Terbuka</li>
    <li>Pokok fitur Gagal Bangun yang Lazim Terjadi pada subbab ini</li>
    <li>Kegiatan pokok: merekam alasan keputusan untuk revisi berikutnya</li>
    <li>Data kunci: kemudahan pasang dan ganti, rekaman alasan teknis, perbandingan antar-kandidat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — kesalahan Sketsa Terbuka; fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi yang memuat kesalahan Sketsa Terbuka: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kesalahan Sketsa Terbuka diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Sketsa Terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk kesalahan Sketsa Terbuka</li>
    <li>Pokok fitur Gagal Bangun yang Lazim Terjadi pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa konsistensi dimensi satuan turunan</li>
    <li>Data kunci: torsi terpasang (N·m), kekasaran permukaan Ra (µm), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — kesalahan Sketsa Terbuka; fitur Gagal Bangun yang Lazim Terjadi: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: MMC, LMC, RFS memodifikasi zona toleransi fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi diambil kasus yang memuat kesalahan Sketsa Terbuka, lalu kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem kernel ACIS dan Parasolid menopang model CAD padat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kesalahan Sketsa Terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi untuk dipakai pada bab berikutnya, "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kesalahan Sketsa Terbuka dan Fitur Gagal Bangun yang Lazim Terjadi dengan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain; Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain; Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain; Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penamaan Fitur — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk penamaan Fitur</li>
    <li>Pokok sketsa agar Pohon Model Mudah Dibaca Orang Lain pada subbab ini</li>
    <li>Kegiatan pokok: menulis kesimpulan terima, bersyarat, atau hitung ulang</li>
    <li>Data kunci: kondisi batas idealisasi, catatan pada lembar hitung, kondisi batas idealisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — penamaan Fitur; sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penamaan Fitur dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penamaan Fitur yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan meletakkan bekal bagi seluruh rangkaian penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Ke depan, hasilnya diteruskan ke "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frame kontrol fitur: simbol, nilai toleransi, datum, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penamaan Fitur tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk penamaan Fitur</li>
    <li>Pokok sketsa agar Pohon Model Mudah Dibaca Orang Lain pada subbab ini</li>
    <li>Kegiatan pokok: menginventarisasi satuan tertukar dan baris tabel bergeser</li>
    <li>Data kunci: jejak kesalahan pada angka lain, pembacaan alat ukur, satuan tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Istilah penyusunnya — penamaan Fitur; sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penamaan Fitur dari awal sampai akhir: rumusan soal, penerapan pakem kernel ACIS dan Parasolid menopang model CAD padat pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penamaan Fitur yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Pada akhir subbab, pembaca sanggup membedakan penamaan Fitur dari sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan memilih pendekatan yang tepat untuk masing-masing di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk penamaan Fitur</li>
    <li>Pokok sketsa agar Pohon Model Mudah Dibaca Orang Lain pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan pertukaran margin keamanan dan biaya dalam angka</li>
    <li>Data kunci: kemudahan pasang dan ganti, angka terpilih untuk gambar kerja, rekaman alasan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Istilah penyusunnya — penamaan Fitur; sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain yang memuat penamaan Fitur: diketahui dan ditanyakan ditulis lebih dulu, pakem kernel ACIS dan Parasolid menopang model CAD padat diterapkan pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penamaan Fitur diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Pada akhir subbab, pembaca sanggup membedakan penamaan Fitur dari sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi dan memilih pendekatan yang tepat untuk masing-masing di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk penamaan Fitur</li>
    <li>Pokok sketsa agar Pohon Model Mudah Dibaca Orang Lain pada subbab ini</li>
    <li>Kegiatan pokok: memperbarui daftar notasi terhadap buku pegangan rujukan</li>
    <li>Data kunci: lebar muka (mm), torsi terpasang (N·m), modul atau diametral pitch</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: frame kontrol fitur: simbol, nilai toleransi, datum. Pembaca dikenalkan pada kosakata pokoknya — penamaan Fitur; sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi; simbol — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penamaan Fitur dari awal sampai akhir: rumusan soal, penerapan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penamaan Fitur yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Pada akhir subbab, pembaca sanggup membedakan penamaan Fitur dari sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk penamaan Fitur</li>
    <li>Pokok sketsa agar Pohon Model Mudah Dibaca Orang Lain pada subbab ini</li>
    <li>Kegiatan pokok: menurunkan pemakaian persamaan dari bentuk umumnya</li>
    <li>Data kunci: koefisien gesek permukaan kontak, kondisi tumpuan ujung, kondisi tumpuan ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: MMC, LMC, RFS memodifikasi zona toleransi fitur. Pembaca dikenalkan pada kosakata pokoknya — penamaan Fitur; sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penamaan Fitur dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penamaan Fitur yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain untuk dipakai pada bab berikutnya, "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penamaan Fitur dan Sketsa agar Pohon Model Mudah Dibaca Orang Lain: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23; Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23; Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23; Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Model 3D dengan Perakitan Digital Buku 22 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk hubungan Model 3D dengan Perakitan Digital Buku 22</li>
    <li>Pokok CAE Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan satuan sudut, putaran, dan torsi secara eksplisit</li>
    <li>Data kunci: jari-jari fillet (mm), tegangan izin (MPa), torsi terpasang (N·m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (hubungan Model 3D dengan Perakitan Digital Buku 22; CAE Buku 23: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 diambil kasus yang memuat hubungan Model 3D dengan Perakitan Digital Buku 22, lalu hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data hubungan Model 3D dengan Perakitan Digital Buku 22 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya meletakkan bekal bagi seluruh rangkaian hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Ke depan, hasilnya diteruskan ke "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 dengan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok hubungan Model 3D dengan Perakitan Digital Buku 22 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk hubungan Model 3D dengan Perakitan Digital Buku 22</li>
    <li>Pokok CAE Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: membedakan bentuk sederhana awal dan bentuk lengkap akhir</li>
    <li>Data kunci: koefisien gesek permukaan kontak, asumsi beban statis ekivalen, sifat material pada suhu kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — hubungan Model 3D dengan Perakitan Digital Buku 22; CAE Buku 23: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 yang memuat hubungan Model 3D dengan Perakitan Digital Buku 22: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Model 3D dengan Perakitan Digital Buku 22 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Model 3D dengan Perakitan Digital Buku 22 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk hubungan Model 3D dengan Perakitan Digital Buku 22</li>
    <li>Pokok CAE Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: pemeriksaan defleksi atau kekakuan, pembulatan ukuran ke standar, pemeriksaan tegangan yang terjadi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — hubungan Model 3D dengan Perakitan Digital Buku 22; CAE Buku 23: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus hubungan Model 3D dengan Perakitan Digital Buku 22 dari awal sampai akhir: rumusan soal, penerapan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data hubungan Model 3D dengan Perakitan Digital Buku 22 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frame kontrol fitur: simbol, nilai toleransi, datum, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai hubungan Model 3D dengan Perakitan Digital Buku 22 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk hubungan Model 3D dengan Perakitan Digital Buku 22</li>
    <li>Pokok CAE Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: memilih baris tabel dari perpotongan dua besaran penentu</li>
    <li>Data kunci: daerah larangan ekstrapolasi, baris beban terdekat, satuan kepala kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (hubungan Model 3D dengan Perakitan Digital Buku 22; CAE Buku 23: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 diambil kasus yang memuat hubungan Model 3D dengan Perakitan Digital Buku 22, lalu hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data hubungan Model 3D dengan Perakitan Digital Buku 22 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Pada akhir subbab, pembaca sanggup membedakan hubungan Model 3D dengan Perakitan Digital Buku 22 dari CAE Buku 23: Kriteria Batas Aman dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk hubungan Model 3D dengan Perakitan Digital Buku 22</li>
    <li>Pokok CAE Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan batas pengendali sebagai angka yang tegas</li>
    <li>Data kunci: faktor keamanan beban tak pasti, kriteria kekakuan, kriteria kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — hubungan Model 3D dengan Perakitan Digital Buku 22; CAE Buku 23: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 diambil kasus yang memuat hubungan Model 3D dengan Perakitan Digital Buku 22, lalu hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data hubungan Model 3D dengan Perakitan Digital Buku 22 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Model 3D dengan Perakitan Digital Buku 22 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk hubungan Model 3D dengan Perakitan Digital Buku 22</li>
    <li>Pokok CAE Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan kejadian menuju kerusakan total</li>
    <li>Data kunci: perubahan warna permukaan, bunyi tidak normal, deformasi permanen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — hubungan Model 3D dengan Perakitan Digital Buku 22; CAE Buku 23: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 yang memuat hubungan Model 3D dengan Perakitan Digital Buku 22: diketahui dan ditanyakan ditulis lebih dulu, pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori diterapkan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Model 3D dengan Perakitan Digital Buku 22 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada mode gagal yang dicegah untuk hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hubungan Model 3D dengan Perakitan Digital Buku 22 dan CAE Buku 23 untuk dipakai pada bab berikutnya, "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam; Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam; Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam; Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Pada akhir subbab, pembaca sanggup membedakan studi Penutup: Model Parametrik Poros Bertingkat dari hub Berlubang Enam: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk studi Penutup: Model Parametrik Poros Bertingkat</li>
    <li>Pokok hub Berlubang Enam pada subbab ini</li>
    <li>Kegiatan pokok: memilih baris tabel dari perpotongan dua besaran penentu</li>
    <li>Data kunci: kolom putaran atau ukuran, kurva faktor koreksi, kolom putaran atau ukuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — studi Penutup: Model Parametrik Poros Bertingkat; hub Berlubang Enam: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis toleransi memakai DoE dan studi sensitivitas FEA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam yang memuat studi Penutup: Model Parametrik Poros Bertingkat: diketahui dan ditanyakan ditulis lebih dulu, pakem frame kontrol fitur: simbol, nilai toleransi, datum diterapkan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada studi Penutup: Model Parametrik Poros Bertingkat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar meletakkan bekal bagi seluruh rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Ke depan, hasilnya diteruskan ke "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil studi Penutup: Model Parametrik Poros Bertingkat dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk studi Penutup: Model Parametrik Poros Bertingkat</li>
    <li>Pokok hub Berlubang Enam pada subbab ini</li>
    <li>Kegiatan pokok: memilih faktor keamanan dari ketidakpastian beban dan material</li>
    <li>Data kunci: batas suhu operasi, faktor keamanan beban tak pasti, faktor keamanan beban tak pasti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (studi Penutup: Model Parametrik Poros Bertingkat; hub Berlubang Enam: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis toleransi memakai DoE dan studi sensitivitas FEA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam yang memuat studi Penutup: Model Parametrik Poros Bertingkat: diketahui dan ditanyakan ditulis lebih dulu, pakem MMC, LMC, RFS memodifikasi zona toleransi fitur diterapkan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada studi Penutup: Model Parametrik Poros Bertingkat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frame kontrol fitur: simbol, nilai toleransi, datum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok studi Penutup: Model Parametrik Poros Bertingkat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk studi Penutup: Model Parametrik Poros Bertingkat</li>
    <li>Pokok hub Berlubang Enam pada subbab ini</li>
    <li>Kegiatan pokok: memilih perubahan desain pencegah yang paling menurunkan risiko</li>
    <li>Data kunci: bunyi tidak normal, bunyi tidak normal, pitting atau skor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (studi Penutup: Model Parametrik Poros Bertingkat; hub Berlubang Enam: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: analisis toleransi memakai DoE dan studi sensitivitas FEA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam diambil kasus yang memuat studi Penutup: Model Parametrik Poros Bertingkat, lalu studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Model Parametrik Poros Bertingkat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam dengan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai studi Penutup: Model Parametrik Poros Bertingkat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk studi Penutup: Model Parametrik Poros Bertingkat</li>
    <li>Pokok hub Berlubang Enam pada subbab ini</li>
    <li>Kegiatan pokok: memastikan ketersediaan suku cadang selama umur mesin</li>
    <li>Data kunci: batas putaran katalog, alternatif merek setara, kode seri katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — studi Penutup: Model Parametrik Poros Bertingkat; hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: analisis toleransi memakai DoE dan studi sensitivitas FEA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam diambil kasus yang memuat studi Penutup: Model Parametrik Poros Bertingkat, lalu studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem MMC, LMC, RFS memodifikasi zona toleransi fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Model Parametrik Poros Bertingkat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam dengan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Pada akhir subbab, pembaca sanggup membedakan studi Penutup: Model Parametrik Poros Bertingkat dari hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk studi Penutup: Model Parametrik Poros Bertingkat</li>
    <li>Pokok hub Berlubang Enam pada subbab ini</li>
    <li>Kegiatan pokok: memburu sumber selisih dari satuan dan kondisi batas</li>
    <li>Data kunci: sumber selisih utama, nama pemeriksa dan tanggal, rumus perkiraan kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: analisis toleransi memakai DoE dan studi sensitivitas FEA. Pembaca dikenalkan pada kosakata pokoknya — studi Penutup: Model Parametrik Poros Bertingkat; hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus studi Penutup: Model Parametrik Poros Bertingkat dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data studi Penutup: Model Parametrik Poros Bertingkat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kernel ACIS dan Parasolid menopang model CAD padat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil studi Penutup: Model Parametrik Poros Bertingkat dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk studi Penutup: Model Parametrik Poros Bertingkat</li>
    <li>Pokok hub Berlubang Enam pada subbab ini</li>
    <li>Kegiatan pokok: merekam penyebab kesalahan berulang untuk pelatihan berikutnya</li>
    <li>Data kunci: jejak kesalahan pada angka lain, diameter dalam dan luar tertukar, pemeriksaan sebelum rakit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: analisis toleransi memakai DoE dan studi sensitivitas FEA. Pembaca dikenalkan pada kosakata pokoknya — studi Penutup: Model Parametrik Poros Bertingkat; hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam yang memuat studi Penutup: Model Parametrik Poros Bertingkat: diketahui dan ditanyakan ditulis lebih dulu, pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori diterapkan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada studi Penutup: Model Parametrik Poros Bertingkat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kernel ACIS dan Parasolid menopang model CAD padat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil studi Penutup: Model Parametrik Poros Bertingkat dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk studi Penutup: Model Parametrik Poros Bertingkat</li>
    <li>Pokok hub Berlubang Enam pada subbab ini</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: syarat pembatal keputusan, tanggal serta pemberi persetujuan, penentu akhir suku cadang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — studi Penutup: Model Parametrik Poros Bertingkat; hub Berlubang Enam: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: analisis toleransi memakai DoE dan studi sensitivitas FEA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam diambil kasus yang memuat studi Penutup: Model Parametrik Poros Bertingkat, lalu studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem frame kontrol fitur: simbol, nilai toleransi, datum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Model Parametrik Poros Bertingkat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam untuk dipakai pada bab berikutnya, "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Model Parametrik Poros Bertingkat dan Hub Berlubang Enam dengan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat; Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat; Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat; Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok satuan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk satuan</li>
    <li>Pokok kepadatan Material pada subbab ini</li>
    <li>Pokok dan Pemeriksaan Massa Model Padat pada subbab ini</li>
    <li>Kegiatan pokok: menandai baris katalog beserta kapasitas dan batas putarannya</li>
    <li>Data kunci: ukuran pasang dan suaian, alternatif merek setara, syarat pelumasan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (satuan; kepadatan Material; dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat yang memuat satuan: diketahui dan ditanyakan ditulis lebih dulu, pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi diterapkan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada satuan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan meletakkan bekal bagi seluruh rangkaian satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Ke depan, hasilnya diteruskan ke "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai satuan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk satuan</li>
    <li>Pokok kepadatan Material pada subbab ini</li>
    <li>Pokok dan Pemeriksaan Massa Model Padat pada subbab ini</li>
    <li>Kegiatan pokok: menulis kesimpulan terima, bersyarat, atau hitung ulang</li>
    <li>Data kunci: catatan pada lembar hitung, catatan pada lembar hitung, toleransi selisih persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (satuan; kepadatan Material; dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat diambil kasus yang memuat satuan, lalu satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem frame kontrol fitur: simbol, nilai toleransi, datum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data satuan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat dengan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara satuan dan kepadatan Material, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil satuan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk satuan</li>
    <li>Pokok kepadatan Material pada subbab ini</li>
    <li>Pokok dan Pemeriksaan Massa Model Padat pada subbab ini</li>
    <li>Kegiatan pokok: memisahkan kesalahan baca alat ukur dari kesalahan baca tabel</li>
    <li>Data kunci: arah beban terbalik, pemeriksaan sebelum rakit, jejak kesalahan pada angka lain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — satuan; kepadatan Material; dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: GD&amp;T: 14 karakteristik geometrik dalam 5 kategori. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus satuan dari awal sampai akhir: rumusan soal, penerapan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data satuan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Pada akhir subbab, pembaca sanggup membedakan satuan dari kepadatan Material dan memilih pendekatan yang tepat untuk masing-masing di dalam satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk satuan</li>
    <li>Pokok kepadatan Material pada subbab ini</li>
    <li>Pokok dan Pemeriksaan Massa Model Padat pada subbab ini</li>
    <li>Kegiatan pokok: membandingkan kandidat pada kekuatan, biaya, dan ketersediaan</li>
    <li>Data kunci: alasan kandidat gugur, kemudahan pasang dan ganti, angka terpilih untuk gambar kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (satuan; kepadatan Material; dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir) diurai lebih dulu, sebab kekeliruan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat diambil kasus yang memuat satuan, lalu satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data satuan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat dengan pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat. Pada akhir subbab, pembaca sanggup membedakan satuan dari kepadatan Material dan memilih pendekatan yang tepat untuk masing-masing di dalam satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk satuan</li>
    <li>Pokok kepadatan Material pada subbab ini</li>
    <li>Pokok dan Pemeriksaan Massa Model Padat pada subbab ini</li>
    <li>Kegiatan pokok: menyusun tabel notasi bab beserta satuannya</li>
    <li>Data kunci: gaya tangensial (N), torsi terpasang (N·m), diameter nominal (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (satuan; kepadatan Material; dan Pemeriksaan Massa Model Padat: Notasi) diurai lebih dulu, sebab kekeliruan pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: frame kontrol fitur: simbol, nilai toleransi, datum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat diambil kasus yang memuat satuan, lalu satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data satuan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat untuk dipakai pada bab berikutnya, "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan satuan, Kepadatan Material, dan Pemeriksaan Massa Model Padat dengan pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data; Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data; Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data; Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil ekspor Model untuk Gambar 2D dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk ekspor Model untuk Gambar 2D</li>
    <li>Pokok kebutuhan Pertukaran Data pada subbab ini</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: angka terpilih untuk gambar kerja, rekaman alasan teknis, angka terpilih untuk gambar kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — ekspor Model untuk Gambar 2D; kebutuhan Pertukaran Data: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ekspor Model untuk Gambar 2D dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ekspor Model untuk Gambar 2D yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya meletakkan bekal bagi seluruh rangkaian ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Ke depan, hasilnya diteruskan ke "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil ekspor Model untuk Gambar 2D dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk ekspor Model untuk Gambar 2D</li>
    <li>Pokok kebutuhan Pertukaran Data pada subbab ini</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: jari-jari fillet (mm), sudut tekan (derajat), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — ekspor Model untuk Gambar 2D; kebutuhan Pertukaran Data: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ekspor Model untuk Gambar 2D dari awal sampai akhir: rumusan soal, penerapan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ekspor Model untuk Gambar 2D yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem MMC, LMC, RFS memodifikasi zona toleransi fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok ekspor Model untuk Gambar 2D tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk ekspor Model untuk Gambar 2D</li>
    <li>Pokok kebutuhan Pertukaran Data pada subbab ini</li>
    <li>Kegiatan pokok: mencatat nomor persamaan rujukan pada buku pegangan</li>
    <li>Data kunci: distribusi beban tidak merata, asumsi beban statis ekivalen, asumsi beban statis ekivalen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (ekspor Model untuk Gambar 2D; kebutuhan Pertukaran Data: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data yang memuat ekspor Model untuk Gambar 2D: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ekspor Model untuk Gambar 2D diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai ekspor Model untuk Gambar 2D — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk ekspor Model untuk Gambar 2D</li>
    <li>Pokok kebutuhan Pertukaran Data pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: pemeriksaan tegangan yang terjadi, pembulatan ukuran ke standar, pemeriksaan defleksi atau kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — ekspor Model untuk Gambar 2D; kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data yang memuat ekspor Model untuk Gambar 2D: diketahui dan ditanyakan ditulis lebih dulu, pakem MMC, LMC, RFS memodifikasi zona toleransi fitur diterapkan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ekspor Model untuk Gambar 2D diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frame kontrol fitur: simbol, nilai toleransi, datum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ASME Y14.5 menjadi rujukan dimensi dan toleransi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Pada akhir subbab, pembaca sanggup membedakan ekspor Model untuk Gambar 2D dari kebutuhan Pertukaran Data: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk ekspor Model untuk Gambar 2D</li>
    <li>Pokok kebutuhan Pertukaran Data pada subbab ini</li>
    <li>Kegiatan pokok: memindahkan satuan kepala kolom ke lembar hitung</li>
    <li>Data kunci: catatan kaki tabel, interpolasi antarbaris, baris beban terdekat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (ekspor Model untuk Gambar 2D; kebutuhan Pertukaran Data: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frame kontrol fitur: simbol, nilai toleransi, datum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data yang memuat ekspor Model untuk Gambar 2D: diketahui dan ditanyakan ditulis lebih dulu, pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi diterapkan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ekspor Model untuk Gambar 2D diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil ekspor Model untuk Gambar 2D dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk ekspor Model untuk Gambar 2D</li>
    <li>Pokok kebutuhan Pertukaran Data pada subbab ini</li>
    <li>Kegiatan pokok: mencatat penolakan beserta angka pelanggarannya</li>
    <li>Data kunci: tegangan luluh material, tegangan luluh material, faktor keamanan beban tak pasti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Istilah penyusunnya — ekspor Model untuk Gambar 2D; kebutuhan Pertukaran Data: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: MMC, LMC, RFS memodifikasi zona toleransi fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ekspor Model untuk Gambar 2D dari awal sampai akhir: rumusan soal, penerapan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi pada ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ekspor Model untuk Gambar 2D yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data untuk dipakai pada bab berikutnya, "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frame kontrol fitur: simbol, nilai toleransi, datum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ekspor Model untuk Gambar 2D dan Kebutuhan Pertukaran Data: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur" (rumpun Gambar Teknik, CAD, dan Simulasi). Isi bab bergerak melalui latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension); Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension); Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension); Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemodelan 3D parametrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: pemeriksaan defleksi atau kekakuan, pembulatan ukuran ke standar, pengulangan hitung bila margin tipis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Pembaca dikenalkan pada kosakata pokoknya — latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kernel ACIS dan Parasolid menopang model CAD padat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) yang memuat latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah: diketahui dan ditanyakan ditulis lebih dulu, pakem frame kontrol fitur: simbol, nilai toleransi, datum diterapkan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah meletakkan bekal bagi seluruh rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Ke depan, hasilnya diteruskan ke "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem analisis toleransi memakai DoE dan studi sensitivitas FEA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kernel ACIS dan Parasolid menopang model CAD padat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Pada akhir subbab, pembaca sanggup membedakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dari grafik Standar dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</li>
    <li>Kegiatan pokok: memilih baris tabel dari perpotongan dua besaran penentu</li>
    <li>Data kunci: catatan kaki tabel, nomor tabel dan edisi standar, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — ASME Y14.5 menjadi rujukan dimensi dan toleransi. Unsur istilah yang menyusunnya (latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: kernel ACIS dan Parasolid menopang model CAD padat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) diambil kasus yang memuat latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel, lalu latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem analisis toleransi memakai DoE dan studi sensitivitas FEA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) dengan pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar, kekeliruan khas pembaca adalah tertukar antara latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan grafik Standar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Pada akhir subbab, pembaca sanggup membedakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dari faktor Keamanannya dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</li>
    <li>Kegiatan pokok: memeriksa beban puncak dan beban normal secara terpisah</li>
    <li>Data kunci: tegangan kerja terbesar, faktor keamanan akibat gagal, batas defleksi fungsional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) yang memuat latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ASME Y14.5 menjadi rujukan dimensi dan toleransi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</li>
    <li>Kegiatan pokok: memetakan tanda awal kerusakan yang dapat diamati</li>
    <li>Data kunci: jadwal pemeriksaan berkala, jadwal pemeriksaan berkala, retak permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Unsur istilah yang menyusunnya (latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) yang memuat latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis toleransi memakai DoE dan studi sensitivitas FEA diterapkan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ASME Y14.5 menjadi rujukan dimensi dan toleransi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</li>
    <li>Kegiatan pokok: membandingkan alternatif merek pada kapasitas dan ukuran pasang</li>
    <li>Data kunci: alasan kandidat gugur, kapasitas beban dinamis, batas putaran katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Gambar Teknik, CAD, dan Simulasi — ASME Y14.5 menjadi rujukan dimensi dan toleransi. Pembaca dikenalkan pada kosakata pokoknya — latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: kernel ACIS dan Parasolid menopang model CAD padat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) diambil kasus yang memuat latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan, lalu latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) dengan pakem frame kontrol fitur: simbol, nilai toleransi, datum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan, kekeliruan khas pembaca adalah tertukar antara latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Pada akhir subbab, pembaca sanggup membedakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</li>
    <li>Kegiatan pokok: memperkirakan orde besaran dari hubungan paling kasar</li>
    <li>Data kunci: pemeriksaan orde besaran, rumus perkiraan kasar, pembanding dua kriteria</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan dari awal sampai akhir: rumusan soal, penerapan pakem frame kontrol fitur: simbol, nilai toleransi, datum pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem analisis toleransi memakai DoE dan studi sensitivitas FEA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ASME Y14.5 menjadi rujukan dimensi dan toleransi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension)</li>
    <li>Kegiatan pokok: menempatkan deteksi dini sebelum tahap perakitan dimulai</li>
    <li>Data kunci: arah beban terbalik, baris tabel bergeser, jejak kesalahan pada angka lain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Gambar Teknik, CAD, dan Simulasi: kernel ACIS dan Parasolid menopang model CAD padat. Pembaca dikenalkan pada kosakata pokoknya — latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ASME Y14.5 menjadi rujukan dimensi dan toleransi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension) yang memuat latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel: diketahui dan ditanyakan ditulis lebih dulu, pakem GD&amp;T: 14 karakteristik geometrik dalam 5 kategori diterapkan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension). Hal-hal di luar itu, termasuk perluasan ke pemodelan permukaan bebas (freeform/surface) mendalam (belum dialokasikan — kandidat buku baru), pemodelan sheet metal detail (belum dialokasikan — kandidat buku baru), dan rendering fotorealistik (di luar 12 bidang: praktik perangkat lunak), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Gambar Teknik, CAD, dan Simulasi. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem MMC, LMC, RFS memodifikasi zona toleransi fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan Mengubah Ukuran Model lewat Dimensi Penggerak (Driving Dimension): Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ASME Y14.5 menjadi rujukan dimensi dan toleransi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>
