<h1>ADC dan DAC: Resolusi dan Akurasi</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> ADC (SAR, sigma-delta, flash); DAC (R-2R ladder, sigma-delta); resolusi (8/12/16/24-bit); sampling rate; quantization error; SNR. TIDAK membahas DAQ systems (di rumpun Akuisisi Data dan Instrumentasi Virtual (Sistem Kendali dan Instrumentasi))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: ADC dan DAC: Resolusi dan Akurasi untuk dipakai pada bab berikutnya, "Model teoretis untuk DAC (R-2R ladder, sigma-delta)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Model teoretis untuk DAC (R-2R ladder, sigma-delta)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta); Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta); Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk DAC (R-2R ladder, sigma-delta) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian model teoretis untuk DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DAC (R-2R ladder dalam model teoretis untuk DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk DAC (R-2R ladder, sigma-delta). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DAC (R-2R ladder, sigma-delta) meletakkan bekal bagi seluruh rangkaian model teoretis untuk DAC (R-2R ladder, sigma-delta). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian model teoretis untuk DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok hubungan dasar DAC (R-2R ladder pada subbab ini</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk DAC (R-2R ladder, sigma-delta) yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DAC (R-2R ladder, sigma-delta) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian model teoretis untuk DAC (R-2R ladder, sigma-delta). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DAC (R-2R ladder dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DAC (R-2R ladder pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian model teoretis untuk DAC (R-2R ladder, sigma-delta). Pada akhir subbab, pembaca sanggup membedakan DAC (R-2R ladder dari sigma-delta) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DAC (R-2R ladder, sigma-delta).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DAC (R-2R ladder dalam model teoretis untuk DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DAC (R-2R ladder, sigma-delta) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DAC (R-2R ladder, sigma-delta) bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DAC (R-2R ladder, sigma-delta) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk DAC (R-2R ladder, sigma-delta) diambil kasus yang memuat DAC (R-2R ladder, lalu DAC (R-2R ladder, sigma-delta) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DAC (R-2R ladder dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DAC (R-2R ladder, sigma-delta) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Sintesis sementara mengenai DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk DAC (R-2R ladder, sigma-delta) dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian model teoretis untuk DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DAC (R-2R ladder dalam model teoretis untuk DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk DAC (R-2R ladder, sigma-delta) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami quantization error". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perbandingan pendekatan dalam memahami quantization error</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar quantization error; Mekanisme quantization error langkah demi langkah; Penerapan quantization error pada kasus nyata; Batas keabsahan dan kegagalan model quantization error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami quantization error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami quantization error</li>
    <li>Pokok hubungan dasar quantization error pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami quantization error. Ruang subbab berikutnya ("Mekanisme quantization error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, quantization error meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami quantization error. Ke depan, hasilnya diteruskan ke "Mekanisme quantization error langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami quantization error dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme quantization error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme quantization error langkah demi langkah dalam perbandingan pendekatan dalam memahami quantization error</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami quantization error. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar quantization error") dan subbab berikutnya ("Penerapan quantization error pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan quantization error pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada quantization error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami quantization error. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan quantization error pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan quantization error pada kasus nyata dalam perbandingan pendekatan dalam memahami quantization error</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami quantization error. Ruang subbab sebelumnya ("Mekanisme quantization error langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme quantization error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami quantization error dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami quantization error</li>
    <li>Pokok kegagalan model quantization error pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan quantization error pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan quantization error pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami quantization error dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait quantization error dalam perbandingan pendekatan dalam memahami quantization error</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model quantization error") dan subbab berikutnya ("Sintesis sementara mengenai quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai quantization error dalam perbandingan pendekatan dalam memahami quantization error</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami quantization error. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami quantization error untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami quantization error dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash); Mekanisme ADC (SAR, sigma-delta, flash) langkah demi langkah; Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash); Salah tafsir yang lazim mengenai ADC (SAR, sigma-delta, flash). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok ADC (SAR tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok hubungan dasar ADC (SAR pada subbab ini</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — ADC (SAR; sigma-delta; flash) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Ruang subbab berikutnya ("Mekanisme ADC (SAR, sigma-delta, flash) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, ADC (SAR, sigma-delta, flash) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Ke depan, hasilnya diteruskan ke "Mekanisme ADC (SAR, sigma-delta, flash) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada ADC (SAR, sigma-delta, flash), kekeliruan khas pembaca adalah tertukar antara ADC (SAR dan sigma-delta, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme ADC (SAR, sigma-delta, flash) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Pada akhir subbab, pembaca sanggup membedakan ADC (SAR dari sigma-delta dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme ADC (SAR dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ADC (SAR, sigma-delta, flash) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — ADC (SAR; sigma-delta; flash) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ADC (SAR, sigma-delta, flash) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ADC (SAR, sigma-delta, flash) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ADC (SAR dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada ADC (SAR, sigma-delta, flash), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ADC (SAR yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ADC (SAR, sigma-delta, flash) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ADC (SAR, sigma-delta, flash) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada ADC (SAR, sigma-delta, flash) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai ADC (SAR — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok kegagalan model ADC (SAR pada subbab ini</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ADC (SAR, sigma-delta, flash) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ADC (SAR, sigma-delta, flash) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ADC (SAR, sigma-delta, flash) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ADC (SAR dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada ADC (SAR, sigma-delta, flash), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ADC (SAR yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ADC (SAR, sigma-delta, flash) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Mekanisme ADC (SAR, sigma-delta, flash) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme ADC (SAR, sigma-delta, flash) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ADC (SAR, sigma-delta, flash) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil ADC (SAR dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai ADC (SAR dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada ADC (SAR, sigma-delta, flash), kekeliruan khas pembaca adalah tertukar antara ADC (SAR dan sigma-delta, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai ADC (SAR — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait ADC (SAR dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ADC (SAR, sigma-delta, flash), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ADC (SAR, sigma-delta, flash).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ADC (SAR, sigma-delta, flash), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) yang memuat ADC (SAR: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada ADC (SAR, sigma-delta, flash) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ADC (SAR diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ADC (SAR, sigma-delta, flash), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok ADC (SAR tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam ADC (SAR dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ADC (SAR, sigma-delta, flash), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — ADC (SAR; sigma-delta; flash) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ADC (SAR, sigma-delta, flash).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ADC (SAR, sigma-delta, flash), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) yang memuat ADC (SAR: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada ADC (SAR, sigma-delta, flash) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ADC (SAR diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ADC (SAR, sigma-delta, flash), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Sintesis sementara mengenai ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok ADC (SAR tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai ADC (SAR dalam batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ADC (SAR, sigma-delta, flash), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (ADC (SAR; sigma-delta; flash)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ADC (SAR, sigma-delta, flash).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ADC (SAR, sigma-delta, flash), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) yang memuat ADC (SAR: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada ADC (SAR, sigma-delta, flash) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ADC (SAR diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ADC (SAR, sigma-delta, flash), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang ADC (SAR, sigma-delta, flash) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai ADC (SAR, sigma-delta, flash)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai ADC (SAR, sigma-delta, flash)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash); Penerapan ADC (SAR, sigma-delta, flash) pada kasus nyata; Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai ADC (SAR, sigma-delta, flash) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian bukti dan data mengenai ADC (SAR, sigma-delta, flash). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok ADC (SAR tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian ADC (SAR dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ADC (SAR, sigma-delta, flash), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (ADC (SAR; sigma-delta; flash)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai ADC (SAR, sigma-delta, flash) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ADC (SAR, sigma-delta, flash).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ADC (SAR, sigma-delta, flash), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai ADC (SAR, sigma-delta, flash) yang memuat ADC (SAR: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada ADC (SAR, sigma-delta, flash) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ADC (SAR diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ADC (SAR, sigma-delta, flash), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai ADC (SAR, sigma-delta, flash) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, ADC (SAR, sigma-delta, flash) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai ADC (SAR, sigma-delta, flash). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian bukti dan data mengenai ADC (SAR, sigma-delta, flash). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok ADC (SAR tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok hubungan dasar ADC (SAR pada subbab ini</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan ADC (SAR, sigma-delta, flash) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan ADC (SAR, sigma-delta, flash) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai ADC (SAR, sigma-delta, flash) dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada ADC (SAR, sigma-delta, flash), kekeliruan khas pembaca adalah tertukar antara ADC (SAR dan sigma-delta, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan ADC (SAR, sigma-delta, flash) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian bukti dan data mengenai ADC (SAR, sigma-delta, flash). Pada akhir subbab, pembaca sanggup membedakan ADC (SAR dari sigma-delta dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan ADC (SAR dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (ADC (SAR; sigma-delta; flash)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai ADC (SAR, sigma-delta, flash) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai ADC (SAR, sigma-delta, flash) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada ADC (SAR, sigma-delta, flash), kekeliruan khas pembaca adalah tertukar antara ADC (SAR dan sigma-delta, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian bukti dan data mengenai ADC (SAR, sigma-delta, flash). Pada akhir subbab, pembaca sanggup membedakan ADC (SAR dari sigma-delta dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait ADC (SAR dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ADC (SAR, sigma-delta, flash) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ADC (SAR, sigma-delta, flash) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ADC (SAR, sigma-delta, flash) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ADC (SAR dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada ADC (SAR, sigma-delta, flash), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ADC (SAR yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ADC (SAR, sigma-delta, flash) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Penerapan ADC (SAR, sigma-delta, flash) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan ADC (SAR, sigma-delta, flash) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ADC (SAR, sigma-delta, flash) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian bukti dan data mengenai ADC (SAR, sigma-delta, flash). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai ADC (SAR — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan ADC (SAR dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai ADC (SAR, sigma-delta, flash) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada sampling rate". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai ADC (SAR, sigma-delta, flash) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada ADC (SAR, sigma-delta, flash), kekeliruan khas pembaca adalah tertukar antara ADC (SAR dan sigma-delta, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Parameter penentu dan sensitivitasnya pada sampling rate</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian sampling rate dan kedudukannya dalam bab ini; Penerapan sampling rate pada kasus nyata; Salah tafsir yang lazim mengenai sampling rate; Teknik pengukuran yang terkait dengan sampling rate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada sampling rate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sampling rate dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sampling rate dalam parameter penentu dan sensitivitasnya pada sampling rate</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada sampling rate. Ruang subbab berikutnya ("Penerapan sampling rate pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sampling rate meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada sampling rate. Ke depan, hasilnya diteruskan ke "Penerapan sampling rate pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sampling rate pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sampling rate pada kasus nyata dalam parameter penentu dan sensitivitasnya pada sampling rate</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada sampling rate. Ruang subbab sebelumnya ("Pengertian sampling rate dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sampling rate dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sampling rate rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada sampling rate. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sampling rate dalam parameter penentu dan sensitivitasnya pada sampling rate</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada sampling rate. Ruang subbab sebelumnya ("Penerapan sampling rate pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sampling rate pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sampling rate rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada sampling rate. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sampling rate dalam parameter penentu dan sensitivitasnya pada sampling rate</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sampling rate") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada sampling rate dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sampling rate, kekeliruan khas pembaca adalah tertukar antara sampling rate dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sampling rate dalam parameter penentu dan sensitivitasnya pada sampling rate</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sampling rate") dan subbab berikutnya ("Sintesis sementara mengenai sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sampling rate dalam parameter penentu dan sensitivitasnya pada sampling rate</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada sampling rate. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada sampling rate untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada sampling rate dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta); Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata; Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta); Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DAC (R-2R ladder pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DAC (R-2R ladder, sigma-delta) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DAC (R-2R ladder, sigma-delta) bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DAC (R-2R ladder, sigma-delta) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) diambil kasus yang memuat DAC (R-2R ladder, lalu DAC (R-2R ladder, sigma-delta) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DAC (R-2R ladder dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DAC (R-2R ladder, sigma-delta) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DAC (R-2R ladder, sigma-delta) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Ke depan, hasilnya diteruskan ke "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Pada akhir subbab, pembaca sanggup membedakan DAC (R-2R ladder dari sigma-delta) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DAC (R-2R ladder dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — DAC (R-2R ladder; sigma-delta) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DAC (R-2R ladder, sigma-delta) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DAC (R-2R ladder dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DAC (R-2R ladder, sigma-delta) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DAC (R-2R ladder, sigma-delta) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DAC (R-2R ladder, sigma-delta) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) diambil kasus yang memuat DAC (R-2R ladder, lalu DAC (R-2R ladder, sigma-delta) dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DAC (R-2R ladder dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DAC (R-2R ladder, sigma-delta) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DAC (R-2R ladder, sigma-delta), kekeliruan khas pembaca adalah tertukar antara DAC (R-2R ladder dan sigma-delta), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DAC (R-2R ladder dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DAC (R-2R ladder — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DAC (R-2R ladder dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DAC (R-2R ladder, sigma-delta) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DAC (R-2R ladder, sigma-delta) bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DAC (R-2R ladder, sigma-delta) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) diambil kasus yang memuat DAC (R-2R ladder, lalu DAC (R-2R ladder, sigma-delta) dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DAC (R-2R ladder dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DAC (R-2R ladder, sigma-delta) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DAC (R-2R ladder — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DAC (R-2R ladder dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami DAC (R-2R ladder, sigma-delta) untuk dipakai pada bab berikutnya, "Model teoretis untuk quantization error". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk quantization error</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian quantization error dan kedudukannya dalam bab ini; Mekanisme quantization error langkah demi langkah; Pertanyaan terbuka terkait quantization error; Sejarah singkat pemahaman tentang quantization error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk quantization error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian quantization error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian model teoretis untuk quantization error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil quantization error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian quantization error dalam model teoretis untuk quantization error</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme quantization error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, quantization error meletakkan bekal bagi seluruh rangkaian model teoretis untuk quantization error. Ke depan, hasilnya diteruskan ke "Mekanisme quantization error langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme quantization error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian model teoretis untuk quantization error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil quantization error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme quantization error langkah demi langkah dalam model teoretis untuk quantization error</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk quantization error. Ruang subbab sebelumnya ("Pengertian quantization error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian quantization error dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada quantization error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk quantization error. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian model teoretis untuk quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait quantization error dalam model teoretis untuk quantization error</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk quantization error. Ruang subbab sebelumnya ("Mekanisme quantization error langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme quantization error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk quantization error dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian model teoretis untuk quantization error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil quantization error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang quantization error dalam model teoretis untuk quantization error</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait quantization error") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian model teoretis untuk quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam quantization error dalam model teoretis untuk quantization error</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk quantization error. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk quantization error untuk dipakai pada bab berikutnya, "Keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta); Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata; Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan DAC (R-2R ladder dari sigma-delta) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DAC (R-2R ladder dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DAC (R-2R ladder, sigma-delta) meletakkan bekal bagi seluruh rangkaian keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DAC (R-2R ladder pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — DAC (R-2R ladder; sigma-delta) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DAC (R-2R ladder, sigma-delta) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DAC (R-2R ladder dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini</li>
    <li>Pokok sigma-delta) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — DAC (R-2R ladder; sigma-delta) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DAC (R-2R ladder, sigma-delta) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DAC (R-2R ladder dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — DAC (R-2R ladder; sigma-delta) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DAC (R-2R ladder, sigma-delta) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DAC (R-2R ladder — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DAC (R-2R ladder dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan DAC (R-2R ladder, sigma-delta) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Model teoretis untuk sampling rate". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Model teoretis untuk sampling rate</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar sampling rate; Mekanisme sampling rate langkah demi langkah; Bukti, data, dan contoh pendukung sampling rate; Pertanyaan terbuka terkait sampling rate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk sampling rate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian model teoretis untuk sampling rate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sampling rate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk sampling rate</li>
    <li>Pokok hubungan dasar sampling rate pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sampling rate langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sampling rate meletakkan bekal bagi seluruh rangkaian model teoretis untuk sampling rate. Ke depan, hasilnya diteruskan ke "Mekanisme sampling rate langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk sampling rate dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sampling rate, kekeliruan khas pembaca adalah tertukar antara sampling rate dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sampling rate langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian model teoretis untuk sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sampling rate langkah demi langkah dalam model teoretis untuk sampling rate</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk sampling rate. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sampling rate") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sampling rate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian model teoretis untuk sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk sampling rate</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sampling rate pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk sampling rate. Ruang subbab sebelumnya ("Mekanisme sampling rate langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sampling rate langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian model teoretis untuk sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sampling rate dalam model teoretis untuk sampling rate</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sampling rate") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk sampling rate dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian model teoretis untuk sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sampling rate dalam model teoretis untuk sampling rate</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk sampling rate. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sampling rate") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian model teoretis untuk sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sampling rate dalam model teoretis untuk sampling rate</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk sampling rate. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sampling rate") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sampling rate rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk sampling rate. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian model teoretis untuk sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sampling rate dalam model teoretis untuk sampling rate</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (sampling rate) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk sampling rate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk sampling rate untuk dipakai pada bab berikutnya, "Mekanisme di balik sampling rate". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Mekanisme di balik sampling rate</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian sampling rate dan kedudukannya dalam bab ini; Mekanisme sampling rate langkah demi langkah; Bukti, data, dan contoh pendukung sampling rate; Batas keabsahan dan kegagalan model sampling rate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik sampling rate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sampling rate dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian mekanisme di balik sampling rate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sampling rate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sampling rate dalam mekanisme di balik sampling rate</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (sampling rate) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik sampling rate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sampling rate. Ruang subbab berikutnya ("Mekanisme sampling rate langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sampling rate meletakkan bekal bagi seluruh rangkaian mekanisme di balik sampling rate. Ke depan, hasilnya diteruskan ke "Mekanisme sampling rate langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sampling rate langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian mekanisme di balik sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sampling rate langkah demi langkah dalam mekanisme di balik sampling rate</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sampling rate dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sampling rate dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sampling rate rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik sampling rate. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian mekanisme di balik sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik sampling rate</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sampling rate pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sampling rate. Ruang subbab sebelumnya ("Mekanisme sampling rate langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sampling rate langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian mekanisme di balik sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik sampling rate</li>
    <li>Pokok kegagalan model sampling rate pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sampling rate") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik sampling rate dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian mekanisme di balik sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sampling rate dalam mekanisme di balik sampling rate</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sampling rate") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik sampling rate dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian mekanisme di balik sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sampling rate dalam mekanisme di balik sampling rate</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik sampling rate untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang sampling rate". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik sampling rate dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sampling rate, kekeliruan khas pembaca adalah tertukar antara sampling rate dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang sampling rate</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui bukti, data, dan contoh pendukung sampling rate; Penerapan sampling rate pada kasus nyata; Salah tafsir yang lazim mengenai sampling rate; Teknik pengukuran yang terkait dengan sampling rate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang sampling rate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian batas keabsahan uraian tentang sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang sampling rate</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sampling rate pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan sampling rate pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sampling rate meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang sampling rate. Ke depan, hasilnya diteruskan ke "Penerapan sampling rate pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sampling rate pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian batas keabsahan uraian tentang sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sampling rate pada kasus nyata dalam batas keabsahan uraian tentang sampling rate</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sampling rate") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sampling rate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengamat Luenberger menempatkan kutub estimasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian batas keabsahan uraian tentang sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sampling rate dalam batas keabsahan uraian tentang sampling rate</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang sampling rate. Ruang subbab sebelumnya ("Penerapan sampling rate pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sampling rate pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang sampling rate dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sampling rate, kekeliruan khas pembaca adalah tertukar antara sampling rate dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian batas keabsahan uraian tentang sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sampling rate dalam batas keabsahan uraian tentang sampling rate</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sampling rate") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang sampling rate dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sampling rate, kekeliruan khas pembaca adalah tertukar antara sampling rate dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian batas keabsahan uraian tentang sampling rate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sampling rate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sampling rate dalam batas keabsahan uraian tentang sampling rate</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (sampling rate) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang sampling rate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang sampling rate. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sampling rate") dan subbab berikutnya ("Sintesis sementara mengenai sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang sampling rate dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian batas keabsahan uraian tentang sampling rate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sampling rate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sampling rate dalam batas keabsahan uraian tentang sampling rate</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang sampling rate. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang sampling rate untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang sampling rate dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit); Mekanisme resolusi (8/12/16/24-bit) langkah demi langkah; Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit); Batas keabsahan dan kegagalan model resolusi (8/12/16/24-bit). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Pada akhir subbab, pembaca sanggup membedakan resolusi (8/12/16/24-bit) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</li>
    <li>Pokok hubungan dasar resolusi (8/12/16/24-bit) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi (8/12/16/24-bit) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (resolusi (8/12/16/24-bit)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi (8/12/16/24-bit) diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi (8/12/16/24-bit) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi (8/12/16/24-bit) dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada resolusi (8/12/16/24-bit), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi (8/12/16/24-bit) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi (8/12/16/24-bit) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme resolusi (8/12/16/24-bit) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resolusi (8/12/16/24-bit) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Ke depan, hasilnya diteruskan ke "Mekanisme resolusi (8/12/16/24-bit) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi (8/12/16/24-bit) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada resolusi (8/12/16/24-bit) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme resolusi (8/12/16/24-bit) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resolusi (8/12/16/24-bit) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resolusi (8/12/16/24-bit) langkah demi langkah dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi (8/12/16/24-bit) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (resolusi (8/12/16/24-bit)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi (8/12/16/24-bit) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi (8/12/16/24-bit) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) diambil kasus yang memuat resolusi (8/12/16/24-bit), lalu resolusi (8/12/16/24-bit) dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi (8/12/16/24-bit) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi (8/12/16/24-bit) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi (8/12/16/24-bit), kekeliruan khas pembaca adalah tertukar antara resolusi (8/12/16/24-bit) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resolusi (8/12/16/24-bit) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resolusi (8/12/16/24-bit) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi (8/12/16/24-bit) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — resolusi (8/12/16/24-bit) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi (8/12/16/24-bit) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi (8/12/16/24-bit) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi (8/12/16/24-bit) dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada resolusi (8/12/16/24-bit), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi (8/12/16/24-bit) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi (8/12/16/24-bit) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Ruang subbab sebelumnya ("Mekanisme resolusi (8/12/16/24-bit) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme resolusi (8/12/16/24-bit) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi (8/12/16/24-bit) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resolusi (8/12/16/24-bit) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</li>
    <li>Pokok kegagalan model resolusi (8/12/16/24-bit) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi (8/12/16/24-bit) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (resolusi (8/12/16/24-bit)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi (8/12/16/24-bit) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi (8/12/16/24-bit) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi (8/12/16/24-bit) dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada resolusi (8/12/16/24-bit), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi (8/12/16/24-bit) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi (8/12/16/24-bit) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)") dan subbab berikutnya ("Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi (8/12/16/24-bit) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Pada akhir subbab, pembaca sanggup membedakan resolusi (8/12/16/24-bit) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resolusi (8/12/16/24-bit) dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resolusi (8/12/16/24-bit), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — resolusi (8/12/16/24-bit) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resolusi (8/12/16/24-bit).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resolusi (8/12/16/24-bit), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) yang memuat resolusi (8/12/16/24-bit): diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada resolusi (8/12/16/24-bit) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resolusi (8/12/16/24-bit) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resolusi (8/12/16/24-bit), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resolusi (8/12/16/24-bit)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi (8/12/16/24-bit) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resolusi (8/12/16/24-bit) dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi (8/12/16/24-bit) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — resolusi (8/12/16/24-bit) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi (8/12/16/24-bit) bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi (8/12/16/24-bit) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) diambil kasus yang memuat resolusi (8/12/16/24-bit), lalu resolusi (8/12/16/24-bit) dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi (8/12/16/24-bit) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi (8/12/16/24-bit) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)") dan subbab berikutnya ("Sintesis sementara mengenai resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi (8/12/16/24-bit), kekeliruan khas pembaca adalah tertukar antara resolusi (8/12/16/24-bit) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi (8/12/16/24-bit). Pada akhir subbab, pembaca sanggup membedakan resolusi (8/12/16/24-bit) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai resolusi (8/12/16/24-bit) dalam besaran dan hubungan kunci pada resolusi (8/12/16/24-bit)</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi (8/12/16/24-bit) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — resolusi (8/12/16/24-bit) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada resolusi (8/12/16/24-bit), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi (8/12/16/24-bit) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi (8/12/16/24-bit) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi (8/12/16/24-bit) dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada resolusi (8/12/16/24-bit), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi (8/12/16/24-bit) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi (8/12/16/24-bit) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada resolusi (8/12/16/24-bit) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai DAC (R-2R ladder, sigma-delta)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi (8/12/16/24-bit) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Bukti dan data mengenai DAC (R-2R ladder, sigma-delta)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta); Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata; Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta); Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai DAC (R-2R ladder, sigma-delta) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DAC (R-2R ladder dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok hubungan dasar DAC (R-2R ladder pada subbab ini</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai DAC (R-2R ladder, sigma-delta) yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DAC (R-2R ladder, sigma-delta) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Ke depan, hasilnya diteruskan ke "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DAC (R-2R ladder, sigma-delta) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DAC (R-2R ladder dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai DAC (R-2R ladder, sigma-delta) yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DAC (R-2R ladder, sigma-delta) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DAC (R-2R ladder dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok kegagalan model DAC (R-2R ladder pada subbab ini</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Pada akhir subbab, pembaca sanggup membedakan DAC (R-2R ladder dari sigma-delta) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DAC (R-2R ladder dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — DAC (R-2R ladder; sigma-delta) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai DAC (R-2R ladder, sigma-delta), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DAC (R-2R ladder, sigma-delta) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DAC (R-2R ladder — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DAC (R-2R ladder dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai DAC (R-2R ladder, sigma-delta) yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DAC (R-2R ladder dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DAC (R-2R ladder dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DAC (R-2R ladder, sigma-delta) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DAC (R-2R ladder, sigma-delta) bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DAC (R-2R ladder, sigma-delta) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai DAC (R-2R ladder, sigma-delta) diambil kasus yang memuat DAC (R-2R ladder, lalu DAC (R-2R ladder, sigma-delta) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DAC (R-2R ladder dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DAC (R-2R ladder, sigma-delta) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai DAC (R-2R ladder, sigma-delta) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang sampling rate". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai DAC (R-2R ladder, sigma-delta) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DAC (R-2R ladder, sigma-delta), kekeliruan khas pembaca adalah tertukar antara DAC (R-2R ladder dan sigma-delta), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang sampling rate</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian sampling rate dan kedudukannya dalam bab ini; Mekanisme sampling rate langkah demi langkah; Penerapan sampling rate pada kasus nyata; Sejarah singkat pemahaman tentang sampling rate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang sampling rate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sampling rate dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian salah tafsir yang lazim tentang sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sampling rate dalam salah tafsir yang lazim tentang sampling rate</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling rate dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling rate bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling rate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang sampling rate diambil kasus yang memuat sampling rate, lalu sampling rate dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling rate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling rate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang sampling rate. Ruang subbab berikutnya ("Mekanisme sampling rate langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sampling rate meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang sampling rate. Ke depan, hasilnya diteruskan ke "Mekanisme sampling rate langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang sampling rate dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sampling rate langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian salah tafsir yang lazim tentang sampling rate. Pada akhir subbab, pembaca sanggup membedakan sampling rate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang sampling rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sampling rate langkah demi langkah dalam salah tafsir yang lazim tentang sampling rate</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — sampling rate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang sampling rate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang sampling rate. Ruang subbab sebelumnya ("Pengertian sampling rate dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sampling rate pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sampling rate dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sampling rate pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sampling rate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengamat Luenberger menempatkan kutub estimasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sampling rate pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian salah tafsir yang lazim tentang sampling rate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling rate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sampling rate pada kasus nyata dalam salah tafsir yang lazim tentang sampling rate</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang sampling rate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sampling rate langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sampling rate langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sampling rate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian salah tafsir yang lazim tentang sampling rate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sampling rate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sampling rate dalam salah tafsir yang lazim tentang sampling rate</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling rate, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — sampling rate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang sampling rate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling rate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling rate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang sampling rate yang memuat sampling rate: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada sampling rate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling rate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling rate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang sampling rate. Ruang subbab sebelumnya ("Penerapan sampling rate pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sampling rate pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sampling rate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sampling rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling rate secara tepat dalam rangkaian salah tafsir yang lazim tentang sampling rate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sampling rate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sampling rate dalam salah tafsir yang lazim tentang sampling rate</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling rate sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (sampling rate) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang sampling rate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling rate diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling rate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling rate dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada sampling rate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling rate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling rate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang sampling rate. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sampling rate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sampling rate" sebagai bekal masuk; tanpa bekal itu, sampling rate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang sampling rate untuk dipakai pada bab berikutnya, "Mekanisme di balik quantization error". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling rate sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mekanisme di balik quantization error</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme quantization error langkah demi langkah; Bukti, data, dan contoh pendukung quantization error; Penerapan quantization error pada kasus nyata; Batas keabsahan dan kegagalan model quantization error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik quantization error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme quantization error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian mekanisme di balik quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme quantization error langkah demi langkah dalam mekanisme di balik quantization error</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik quantization error. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, quantization error meletakkan bekal bagi seluruh rangkaian mekanisme di balik quantization error. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik quantization error dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian mekanisme di balik quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik quantization error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung quantization error pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik quantization error. Ruang subbab sebelumnya ("Mekanisme quantization error langkah demi langkah") dan subbab berikutnya ("Penerapan quantization error pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme quantization error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan quantization error pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik quantization error dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan quantization error pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian mekanisme di balik quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan quantization error pada kasus nyata dalam mekanisme di balik quantization error</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung quantization error") dan subbab berikutnya ("Batas keabsahan dan kegagalan model quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada quantization error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik quantization error. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian mekanisme di balik quantization error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil quantization error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik quantization error</li>
    <li>Pokok kegagalan model quantization error pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik quantization error. Ruang subbab sebelumnya ("Penerapan quantization error pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan quantization error pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian mekanisme di balik quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai quantization error dalam mekanisme di balik quantization error</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik quantization error. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik quantization error untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada quantization error". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada quantization error</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian quantization error dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar quantization error; Bukti, data, dan contoh pendukung quantization error; Batas keabsahan dan kegagalan model quantization error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada quantization error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian quantization error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian quantization error dalam parameter penentu dan sensitivitasnya pada quantization error</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada quantization error. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, quantization error meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada quantization error. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada quantization error</li>
    <li>Pokok hubungan dasar quantization error pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian quantization error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian quantization error dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada quantization error dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada quantization error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung quantization error pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada quantization error. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar quantization error") dan subbab berikutnya ("Batas keabsahan dan kegagalan model quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada quantization error dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada quantization error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil quantization error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada quantization error</li>
    <li>Pokok kegagalan model quantization error pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung quantization error") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam quantization error dalam parameter penentu dan sensitivitasnya pada quantization error</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada quantization error untuk dipakai pada bab berikutnya, "Mekanisme di balik resolusi (8/12/16/24-bit)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Mekanisme di balik resolusi (8/12/16/24-bit)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit); Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit); Salah tafsir yang lazim mengenai resolusi (8/12/16/24-bit); Pertanyaan terbuka terkait resolusi (8/12/16/24-bit). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik resolusi (8/12/16/24-bit) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian mekanisme di balik resolusi (8/12/16/24-bit). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resolusi (8/12/16/24-bit) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik resolusi (8/12/16/24-bit)</li>
    <li>Pokok hubungan dasar resolusi (8/12/16/24-bit) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi (8/12/16/24-bit) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — resolusi (8/12/16/24-bit) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik resolusi (8/12/16/24-bit). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi (8/12/16/24-bit) bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi (8/12/16/24-bit) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik resolusi (8/12/16/24-bit) diambil kasus yang memuat resolusi (8/12/16/24-bit), lalu resolusi (8/12/16/24-bit) dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi (8/12/16/24-bit) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi (8/12/16/24-bit) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik resolusi (8/12/16/24-bit). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resolusi (8/12/16/24-bit) meletakkan bekal bagi seluruh rangkaian mekanisme di balik resolusi (8/12/16/24-bit). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik resolusi (8/12/16/24-bit) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi (8/12/16/24-bit), kekeliruan khas pembaca adalah tertukar antara resolusi (8/12/16/24-bit) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian mekanisme di balik resolusi (8/12/16/24-bit). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resolusi (8/12/16/24-bit) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik resolusi (8/12/16/24-bit)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resolusi (8/12/16/24-bit) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi (8/12/16/24-bit) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (resolusi (8/12/16/24-bit)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik resolusi (8/12/16/24-bit) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi (8/12/16/24-bit) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi (8/12/16/24-bit) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi (8/12/16/24-bit) dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada resolusi (8/12/16/24-bit), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi (8/12/16/24-bit) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi (8/12/16/24-bit) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik resolusi (8/12/16/24-bit) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi (8/12/16/24-bit) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian mekanisme di balik resolusi (8/12/16/24-bit). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resolusi (8/12/16/24-bit) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai resolusi (8/12/16/24-bit) dalam mekanisme di balik resolusi (8/12/16/24-bit)</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi (8/12/16/24-bit) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — resolusi (8/12/16/24-bit) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik resolusi (8/12/16/24-bit), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi (8/12/16/24-bit) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi (8/12/16/24-bit) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi (8/12/16/24-bit) dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada resolusi (8/12/16/24-bit), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi (8/12/16/24-bit) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi (8/12/16/24-bit) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik resolusi (8/12/16/24-bit). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)") dan subbab berikutnya ("Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi (8/12/16/24-bit) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada resolusi (8/12/16/24-bit) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik resolusi (8/12/16/24-bit). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian mekanisme di balik resolusi (8/12/16/24-bit). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi (8/12/16/24-bit) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resolusi (8/12/16/24-bit) dalam mekanisme di balik resolusi (8/12/16/24-bit)</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi (8/12/16/24-bit) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — resolusi (8/12/16/24-bit) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik resolusi (8/12/16/24-bit). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi (8/12/16/24-bit) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi (8/12/16/24-bit) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik resolusi (8/12/16/24-bit) diambil kasus yang memuat resolusi (8/12/16/24-bit), lalu resolusi (8/12/16/24-bit) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi (8/12/16/24-bit) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi (8/12/16/24-bit) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik resolusi (8/12/16/24-bit) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai resolusi (8/12/16/24-bit)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resolusi (8/12/16/24-bit)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik resolusi (8/12/16/24-bit) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang resolusi (8/12/16/24-bit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi (8/12/16/24-bit) secara tepat dalam rangkaian mekanisme di balik resolusi (8/12/16/24-bit). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi (8/12/16/24-bit) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resolusi (8/12/16/24-bit) dalam mekanisme di balik resolusi (8/12/16/24-bit)</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resolusi (8/12/16/24-bit), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — resolusi (8/12/16/24-bit) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik resolusi (8/12/16/24-bit). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resolusi (8/12/16/24-bit).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resolusi (8/12/16/24-bit), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik resolusi (8/12/16/24-bit) yang memuat resolusi (8/12/16/24-bit): diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada resolusi (8/12/16/24-bit) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resolusi (8/12/16/24-bit) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resolusi (8/12/16/24-bit), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik resolusi (8/12/16/24-bit). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resolusi (8/12/16/24-bit)" sebagai bekal masuk; tanpa bekal itu, resolusi (8/12/16/24-bit) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik resolusi (8/12/16/24-bit) untuk dipakai pada bab berikutnya, "ADC (SAR, sigma-delta, flash)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: ADC (SAR, sigma-delta, flash)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash); Bukti, data, dan contoh pendukung ADC (SAR, sigma-delta, flash); Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan ADC (SAR, sigma-delta, flash) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian ADC (SAR, sigma-delta, flash). Pada akhir subbab, pembaca sanggup membedakan ADC (SAR dari sigma-delta dan memilih pendekatan yang tepat untuk masing-masing di dalam ADC (SAR, sigma-delta, flash).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian ADC (SAR dalam ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — ADC (SAR; sigma-delta; flash) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ADC (SAR, sigma-delta, flash), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ADC (SAR, sigma-delta, flash). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, ADC (SAR, sigma-delta, flash) meletakkan bekal bagi seluruh rangkaian ADC (SAR, sigma-delta, flash). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan ADC (SAR, sigma-delta, flash) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian ADC (SAR, sigma-delta, flash). Pada akhir subbab, pembaca sanggup membedakan ADC (SAR dari sigma-delta dan memilih pendekatan yang tepat untuk masing-masing di dalam ADC (SAR, sigma-delta, flash).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok hubungan dasar ADC (SAR pada subbab ini</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (ADC (SAR; sigma-delta; flash)) diurai lebih dulu, sebab kekeliruan pada ADC (SAR, sigma-delta, flash) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ADC (SAR, sigma-delta, flash) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian ADC (SAR, sigma-delta, flash) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan ADC (SAR, sigma-delta, flash) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada ADC (SAR, sigma-delta, flash), kekeliruan khas pembaca adalah tertukar antara ADC (SAR dan sigma-delta, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian ADC (SAR, sigma-delta, flash). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil ADC (SAR dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung ADC (SAR pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah ADC (SAR, sigma-delta, flash), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — ADC (SAR; sigma-delta; flash) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ADC (SAR, sigma-delta, flash), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks ADC (SAR, sigma-delta, flash).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada ADC (SAR, sigma-delta, flash), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ADC (SAR, sigma-delta, flash) yang memuat ADC (SAR: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada ADC (SAR, sigma-delta, flash) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada ADC (SAR diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada ADC (SAR, sigma-delta, flash), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian ADC (SAR, sigma-delta, flash). Pada akhir subbab, pembaca sanggup membedakan ADC (SAR dari sigma-delta dan memilih pendekatan yang tepat untuk masing-masing di dalam ADC (SAR, sigma-delta, flash).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok kegagalan model ADC (SAR pada subbab ini</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan ADC (SAR, sigma-delta, flash) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian ADC (SAR, sigma-delta, flash). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai ADC (SAR — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang ADC (SAR dalam ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ADC (SAR, sigma-delta, flash) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — ADC (SAR; sigma-delta; flash) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ADC (SAR, sigma-delta, flash), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ADC (SAR, sigma-delta, flash) diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ADC (SAR, sigma-delta, flash) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ADC (SAR dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada ADC (SAR, sigma-delta, flash), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ADC (SAR yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ADC (SAR, sigma-delta, flash) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ADC (SAR, sigma-delta, flash) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan ADC (SAR, sigma-delta, flash)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ADC (SAR, sigma-delta, flash) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan ADC (SAR, sigma-delta, flash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ADC (SAR, sigma-delta, flash) secara tepat dalam rangkaian ADC (SAR, sigma-delta, flash). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil ADC (SAR dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan ADC (SAR dalam ADC (SAR, sigma-delta, flash)</li>
    <li>Pokok sigma-delta pada subbab ini</li>
    <li>Pokok flash) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: ADC (SAR, sigma-delta, flash) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — ADC (SAR; sigma-delta; flash) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ADC (SAR, sigma-delta, flash). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ADC (SAR, sigma-delta, flash) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal ADC (SAR, sigma-delta, flash) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ADC (SAR, sigma-delta, flash) diambil kasus yang memuat ADC (SAR, lalu ADC (SAR, sigma-delta, flash) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data ADC (SAR dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga ADC (SAR, sigma-delta, flash) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ADC (SAR, sigma-delta, flash). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang ADC (SAR, sigma-delta, flash)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang ADC (SAR, sigma-delta, flash)" sebagai bekal masuk; tanpa bekal itu, ADC (SAR, sigma-delta, flash) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ADC (SAR, sigma-delta, flash) untuk dipakai pada bab berikutnya, "Quantization error". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan ADC (SAR, sigma-delta, flash) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada ADC (SAR, sigma-delta, flash), kekeliruan khas pembaca adalah tertukar antara ADC (SAR dan sigma-delta, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Quantization error</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar quantization error; Penerapan quantization error pada kasus nyata; Salah tafsir yang lazim mengenai quantization error; Pertanyaan terbuka terkait quantization error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan quantization error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam quantization error</li>
    <li>Pokok hubungan dasar quantization error pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam quantization error. Ruang subbab berikutnya ("Penerapan quantization error pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, quantization error meletakkan bekal bagi seluruh rangkaian quantization error. Ke depan, hasilnya diteruskan ke "Penerapan quantization error pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada quantization error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam quantization error. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan quantization error pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan quantization error pada kasus nyata dalam quantization error</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar quantization error") dan subbab berikutnya ("Salah tafsir yang lazim mengenai quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan quantization error dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian quantization error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil quantization error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai quantization error dalam quantization error</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam quantization error. Ruang subbab sebelumnya ("Penerapan quantization error pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan quantization error pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan quantization error dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait quantization error dalam quantization error</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai quantization error") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan quantization error dalam quantization error</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait quantization error") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada quantization error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam quantization error. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam quantization error dalam quantization error</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di quantization error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam quantization error. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan quantization error") dan subbab berikutnya ("Sintesis sementara mengenai quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai quantization error dalam quantization error</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam quantization error. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal quantization error untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme DAC (R-2R ladder, sigma-delta) langkah demi langkah; Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta); Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata; Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme DAC (R-2R ladder, sigma-delta) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DAC (R-2R ladder — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DAC (R-2R ladder dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DAC (R-2R ladder, sigma-delta) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DAC (R-2R ladder, sigma-delta) diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DAC (R-2R ladder, sigma-delta) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DAC (R-2R ladder dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada DAC (R-2R ladder, sigma-delta), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DAC (R-2R ladder yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DAC (R-2R ladder, sigma-delta) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DAC (R-2R ladder, sigma-delta) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DAC (R-2R ladder, sigma-delta) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DAC (R-2R ladder, sigma-delta) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DAC (R-2R ladder tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DAC (R-2R ladder pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — DAC (R-2R ladder; sigma-delta) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme DAC (R-2R ladder, sigma-delta) langkah demi langkah") dan subbab berikutnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DAC (R-2R ladder, sigma-delta) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DAC (R-2R ladder — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DAC (R-2R ladder dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DAC (R-2R ladder, sigma-delta) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DAC (R-2R ladder, sigma-delta) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DAC (R-2R ladder, sigma-delta) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) diambil kasus yang memuat DAC (R-2R ladder, lalu DAC (R-2R ladder, sigma-delta) dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DAC (R-2R ladder dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DAC (R-2R ladder, sigma-delta) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DAC (R-2R ladder, sigma-delta), kekeliruan khas pembaca adalah tertukar antara DAC (R-2R ladder dan sigma-delta), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Pada akhir subbab, pembaca sanggup membedakan DAC (R-2R ladder dari sigma-delta) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok kegagalan model DAC (R-2R ladder pada subbab ini</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DAC (R-2R ladder, sigma-delta), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DAC (R-2R ladder, sigma-delta).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) yang memuat DAC (R-2R ladder: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada DAC (R-2R ladder, sigma-delta) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DAC (R-2R ladder diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DAC (R-2R ladder, sigma-delta), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DAC (R-2R ladder, sigma-delta) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DAC (R-2R ladder, sigma-delta)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan DAC (R-2R ladder, sigma-delta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DAC (R-2R ladder, sigma-delta) secara tepat dalam rangkaian pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DAC (R-2R ladder — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DAC (R-2R ladder dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta)</li>
    <li>Pokok sigma-delta) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DAC (R-2R ladder, sigma-delta) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (DAC (R-2R ladder; sigma-delta)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DAC (R-2R ladder, sigma-delta) bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DAC (R-2R ladder, sigma-delta) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) diambil kasus yang memuat DAC (R-2R ladder, lalu DAC (R-2R ladder, sigma-delta) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DAC (R-2R ladder dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DAC (R-2R ladder, sigma-delta) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model DAC (R-2R ladder, sigma-delta)" sebagai bekal masuk; tanpa bekal itu, DAC (R-2R ladder, sigma-delta) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) untuk dipakai pada bab berikutnya, "Keterkaitan quantization error dengan bahasan lain di buku ini". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar DAC (R-2R ladder, sigma-delta) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DAC (R-2R ladder, sigma-delta), kekeliruan khas pembaca adalah tertukar antara DAC (R-2R ladder dan sigma-delta), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Keterkaitan quantization error dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar quantization error; Penerapan quantization error pada kasus nyata; Sejarah singkat pemahaman tentang quantization error; Teknik pengukuran yang terkait dengan quantization error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan quantization error dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian keterkaitan quantization error dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan quantization error dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar quantization error pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan quantization error dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan quantization error dengan bahasan lain di buku ini yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan quantization error dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan quantization error pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, quantization error meletakkan bekal bagi seluruh rangkaian keterkaitan quantization error dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan quantization error pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada quantization error ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan quantization error pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian keterkaitan quantization error dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan quantization error pada kasus nyata dalam keterkaitan quantization error dengan bahasan lain di buku ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — quantization error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan quantization error dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan quantization error dengan bahasan lain di buku ini diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan quantization error dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar quantization error") dan subbab berikutnya ("Sejarah singkat pemahaman tentang quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan quantization error dengan bahasan lain di buku ini dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian keterkaitan quantization error dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang quantization error dalam keterkaitan quantization error dengan bahasan lain di buku ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada keterkaitan quantization error dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan quantization error dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan quantization error pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan quantization error pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian keterkaitan quantization error dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan quantization error dalam keterkaitan quantization error dengan bahasan lain di buku ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada keterkaitan quantization error dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan quantization error dengan bahasan lain di buku ini diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan quantization error dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang quantization error") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan quantization error dengan bahasan lain di buku ini dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian keterkaitan quantization error dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam quantization error dalam keterkaitan quantization error dengan bahasan lain di buku ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada keterkaitan quantization error dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan quantization error dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan quantization error dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang quantization error". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sejarah perkembangan pemahaman tentang quantization error</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian quantization error dan kedudukannya dalam bab ini; Mekanisme quantization error langkah demi langkah; Batas keabsahan dan kegagalan model quantization error; Teknik pengukuran yang terkait dengan quantization error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang quantization error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian quantization error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang quantization error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai quantization error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian quantization error dalam sejarah perkembangan pemahaman tentang quantization error</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme quantization error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, quantization error meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang quantization error. Ke depan, hasilnya diteruskan ke "Mekanisme quantization error langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang quantization error dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme quantization error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme quantization error langkah demi langkah dalam sejarah perkembangan pemahaman tentang quantization error</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian quantization error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian quantization error dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang quantization error dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang quantization error</li>
    <li>Pokok kegagalan model quantization error pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang quantization error. Ruang subbab sebelumnya ("Mekanisme quantization error langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme quantization error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang quantization error. Pada akhir subbab, pembaca sanggup membedakan quantization error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang quantization error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan quantization error dalam sejarah perkembangan pemahaman tentang quantization error</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: quantization error dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada quantization error bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal quantization error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang quantization error diambil kasus yang memuat quantization error, lalu quantization error dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data quantization error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga quantization error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang quantization error. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model quantization error") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang quantization error dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada quantization error, kekeliruan khas pembaca adalah tertukar antara quantization error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang quantization error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil quantization error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam quantization error dalam sejarah perkembangan pemahaman tentang quantization error</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti quantization error sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — quantization error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang quantization error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur quantization error diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi quantization error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus quantization error dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada quantization error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data quantization error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang quantization error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang quantization error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan quantization error") dan subbab berikutnya ("Sintesis sementara mengenai quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai quantization error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil quantization error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai quantization error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan quantization error secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang quantization error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok quantization error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai quantization error dalam sejarah perkembangan pemahaman tentang quantization error</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah quantization error, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (quantization error) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang quantization error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks quantization error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada quantization error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang quantization error yang memuat quantization error: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada quantization error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada quantization error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada quantization error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang quantization error. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam quantization error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam quantization error" sebagai bekal masuk; tanpa bekal itu, quantization error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang quantization error untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "ADC dan DAC: Resolusi dan Akurasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: ADC dan DAC: Resolusi dan Akurasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Kendali Digital, Estimasi, dan Filter Kalman. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
