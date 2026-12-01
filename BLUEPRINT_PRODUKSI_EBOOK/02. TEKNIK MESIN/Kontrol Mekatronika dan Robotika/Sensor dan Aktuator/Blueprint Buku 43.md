<h1>Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</h1>

<h2>Daftar Bab Buku 43</h2>

<p><strong>Batas Cakupan:</strong> Sensor kedekatan (proximity): induktif (target logam), kapasitif (target non-logam), magnetik (reed switch, sensor hall), ultrasonik switch, fotoelektrik (through-beam, retro-reflective, diffuse — dengan background suppression); istilah sensing distance, hysteresis, frekuensi switching; output NPN/PNP, NO/NC; wiring 2-, 3-, 4-kawat; pemilihan terhadap target, lingkungan, dan kecepatan; debounce dan proteksi noise. Sensor jarak dan proximity dalam persepsi robot ada di Buku 32 (Kontrol Mekatronika dan Robotika); di sini jenis, output, dan pemasangannya. TIDAK membahas desain osilator/TX-RX di tingkat elektronik (milik cabang Elektronika, Semikonduktor, dan Mikroelektronika di bidang 04 KELISTRIKAN), tidak membahas keselamatan fungsional dan safety-rated sensor (milik Buku 22 di rumpun PLC, SCADA, dan Otomasi Pabrik dan rumpun K3 dan Ergonomi Industri), dan tidak membahas pemilihan saklar listrik detail untuk panel (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder inkremental menghitung pulsa; absolut membaca kode posisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dengan pakem strain gauge: faktor gauge ±2 untuk foil logam; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem strain gauge: faktor gauge ±2 untuk foil logam, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder inkremental menghitung pulsa; absolut membaca kode posisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat; Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata; Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wiring 2-, 3-, 4-kawat, dibaca persis dalam pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wiring 2-, 3-, 4-kawat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wiring 2-, 3-, 4-kawat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat yang memuat wiring 2-: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada wiring 2-, 3-, 4-kawat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wiring 2- diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wiring 2-, 3-, 4-kawat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wiring 2-, 3-, 4-kawat meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wiring 2- dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok hubungan dasar wiring 2- pada subbab ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wiring 2-, 3-, 4-kawat dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wiring 2-, 3-, 4-kawat bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wiring 2-, 3-, 4-kawat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat diambil kasus yang memuat wiring 2-, lalu wiring 2-, 3-, 4-kawat dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wiring 2- dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wiring 2-, 3-, 4-kawat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat dengan pakem strain gauge: faktor gauge ±2 untuk foil logam; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wiring 2-, 3-, 4-kawat, kekeliruan khas pembaca adalah tertukar antara wiring 2- dan 4-kawat, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wiring 2- tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wiring 2-, 3-, 4-kawat dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wiring 2-, 3-, 4-kawat bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wiring 2-, 3-, 4-kawat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat diambil kasus yang memuat wiring 2-, lalu wiring 2-, 3-, 4-kawat dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wiring 2- dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wiring 2-, 3-, 4-kawat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wiring 2-, 3-, 4-kawat, kekeliruan khas pembaca adalah tertukar antara wiring 2- dan 4-kawat, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wiring 2- dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wiring 2-, 3-, 4-kawat dipahami mengikuti pakem kelompok Sensor dan Aktuator — RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (wiring 2-; 4-kawat) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wiring 2-, 3-, 4-kawat bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wiring 2-, 3-, 4-kawat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat diambil kasus yang memuat wiring 2-, lalu wiring 2-, 3-, 4-kawat dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wiring 2- dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wiring 2-, 3-, 4-kawat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wiring 2-, 3-, 4-kawat, kekeliruan khas pembaca adalah tertukar antara wiring 2- dan 4-kawat, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wiring 2- tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wiring 2-, 3-, 4-kawat, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — wiring 2-; 4-kawat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wiring 2-, 3-, 4-kawat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wiring 2-, 3-, 4-kawat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat yang memuat wiring 2-: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada wiring 2-, 3-, 4-kawat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wiring 2- diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wiring 2-, 3-, 4-kawat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat untuk dipakai pada bab berikutnya, "Keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini; Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah; Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat; Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wiring 2- — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wiring 2-, 3-, 4-kawat, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — wiring 2-; 4-kawat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wiring 2-, 3-, 4-kawat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wiring 2-, 3-, 4-kawat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini yang memuat wiring 2-: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada wiring 2-, 3-, 4-kawat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wiring 2- diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wiring 2-, 3-, 4-kawat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wiring 2-, 3-, 4-kawat meletakkan bekal bagi seluruh rangkaian keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wiring 2-, 3-, 4-kawat, dibaca persis dalam pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (wiring 2-; 4-kawat) diurai lebih dulu, sebab kekeliruan pada keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wiring 2-, 3-, 4-kawat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wiring 2-, 3-, 4-kawat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini yang memuat wiring 2-: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada wiring 2-, 3-, 4-kawat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wiring 2- diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wiring 2-, 3-, 4-kawat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wiring 2-, 3-, 4-kawat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan-balik tertutup; stepper umumnya terbuka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model wiring 2- pada subbab ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wiring 2-, 3-, 4-kawat sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — wiring 2-; 4-kawat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wiring 2-, 3-, 4-kawat diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wiring 2-, 3-, 4-kawat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wiring 2- dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada wiring 2-, 3-, 4-kawat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wiring 2- yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wiring 2-, 3-, 4-kawat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wiring 2-, 3-, 4-kawat sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wiring 2-, 3-, 4-kawat, dibaca persis dalam pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wiring 2-, 3-, 4-kawat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wiring 2-, 3-, 4-kawat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini yang memuat wiring 2-: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada wiring 2-, 3-, 4-kawat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wiring 2- diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wiring 2-, 3-, 4-kawat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wiring 2-, 3-, 4-kawat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (strain gauge: faktor gauge ±2 untuk foil logam); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wiring 2- tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wiring 2-, 3-, 4-kawat, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wiring 2-, 3-, 4-kawat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wiring 2-, 3-, 4-kawat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini yang memuat wiring 2-: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada wiring 2-, 3-, 4-kawat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wiring 2- diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wiring 2-, 3-, 4-kawat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pendalaman: sensor kedekatan (proximity): induktif (target logam)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pendalaman: sensor kedekatan (proximity): induktif (target logam)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini; Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata; Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam); Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: sensor kedekatan (proximity): induktif (target logam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian pendalaman: sensor kedekatan (proximity): induktif (target logam). Pada akhir subbab, pembaca sanggup membedakan sensor kedekatan (proximity): induktif (target logam) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: sensor kedekatan (proximity): induktif (target logam).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensor kedekatan (proximity): induktif (target logam) dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensor kedekatan (proximity): induktif (target logam) bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensor kedekatan (proximity): induktif (target logam) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: sensor kedekatan (proximity): induktif (target logam) diambil kasus yang memuat sensor kedekatan (proximity): induktif (target logam), lalu sensor kedekatan (proximity): induktif (target logam) dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensor kedekatan (proximity): induktif (target logam) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensor kedekatan (proximity): induktif (target logam) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sensor kedekatan (proximity): induktif (target logam) meletakkan bekal bagi seluruh rangkaian pendalaman: sensor kedekatan (proximity): induktif (target logam). Ke depan, hasilnya diteruskan ke "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: sensor kedekatan (proximity): induktif (target logam) dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian pendalaman: sensor kedekatan (proximity): induktif (target logam). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensor kedekatan (proximity): induktif (target logam) dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensor kedekatan (proximity): induktif (target logam) bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensor kedekatan (proximity): induktif (target logam) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: sensor kedekatan (proximity): induktif (target logam) diambil kasus yang memuat sensor kedekatan (proximity): induktif (target logam), lalu sensor kedekatan (proximity): induktif (target logam) dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensor kedekatan (proximity): induktif (target logam) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensor kedekatan (proximity): induktif (target logam) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: sensor kedekatan (proximity): induktif (target logam) dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sensor kedekatan (proximity): induktif (target logam), kekeliruan khas pembaca adalah tertukar antara sensor kedekatan (proximity): induktif (target logam) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian pendalaman: sensor kedekatan (proximity): induktif (target logam). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensor kedekatan (proximity): induktif (target logam) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — sensor kedekatan (proximity): induktif (target logam) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: sensor kedekatan (proximity): induktif (target logam) yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sensor kedekatan (proximity): induktif (target logam) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian pendalaman: sensor kedekatan (proximity): induktif (target logam). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (sensor kedekatan (proximity): induktif (target logam)) diurai lebih dulu, sebab kekeliruan pada pendalaman: sensor kedekatan (proximity): induktif (target logam) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: sensor kedekatan (proximity): induktif (target logam) yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian pendalaman: sensor kedekatan (proximity): induktif (target logam). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensor kedekatan (proximity): induktif (target logam) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: sensor kedekatan (proximity): induktif (target logam) yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sensor kedekatan (proximity): induktif (target logam) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian pendalaman: sensor kedekatan (proximity): induktif (target logam). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensor kedekatan (proximity): induktif (target logam) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — sensor kedekatan (proximity): induktif (target logam) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: sensor kedekatan (proximity): induktif (target logam) yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: sensor kedekatan (proximity): induktif (target logam) untuk dipakai pada bab berikutnya, "Mekanisme di balik sensor kedekatan (proximity): induktif (target logam)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui bukti, data, dan contoh pendukung sensor kedekatan (proximity): induktif (target logam); Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata; Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam); Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik sensor kedekatan (proximity): induktif (target logam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sensor kedekatan (proximity): induktif (target logam) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sensor kedekatan (proximity): induktif (target logam) pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sensor kedekatan (proximity): induktif (target logam) yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sensor kedekatan (proximity): induktif (target logam) meletakkan bekal bagi seluruh rangkaian mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ke depan, hasilnya diteruskan ke "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sensor kedekatan (proximity): induktif (target logam) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensor kedekatan (proximity): induktif (target logam) dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — sensor kedekatan (proximity): induktif (target logam) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensor kedekatan (proximity): induktif (target logam) bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensor kedekatan (proximity): induktif (target logam) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik sensor kedekatan (proximity): induktif (target logam) diambil kasus yang memuat sensor kedekatan (proximity): induktif (target logam), lalu sensor kedekatan (proximity): induktif (target logam) dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensor kedekatan (proximity): induktif (target logam) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensor kedekatan (proximity): induktif (target logam) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik sensor kedekatan (proximity): induktif (target logam) dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sensor kedekatan (proximity): induktif (target logam), kekeliruan khas pembaca adalah tertukar antara sensor kedekatan (proximity): induktif (target logam) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensor kedekatan (proximity): induktif (target logam) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sensor kedekatan (proximity): induktif (target logam) yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensor kedekatan (proximity): induktif (target logam) sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (sensor kedekatan (proximity): induktif (target logam)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik sensor kedekatan (proximity): induktif (target logam) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensor kedekatan (proximity): induktif (target logam) diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensor kedekatan (proximity): induktif (target logam) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensor kedekatan (proximity): induktif (target logam) dari awal sampai akhir: rumusan soal, penerapan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi pada sensor kedekatan (proximity): induktif (target logam), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensor kedekatan (proximity): induktif (target logam) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensor kedekatan (proximity): induktif (target logam) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensor kedekatan (proximity): induktif (target logam) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sensor kedekatan (proximity): induktif (target logam) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensor kedekatan (proximity): induktif (target logam) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sensor kedekatan (proximity): induktif (target logam) yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sensor kedekatan (proximity): induktif (target logam) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensor kedekatan (proximity): induktif (target logam) sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (sensor kedekatan (proximity): induktif (target logam)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik sensor kedekatan (proximity): induktif (target logam) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensor kedekatan (proximity): induktif (target logam) diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensor kedekatan (proximity): induktif (target logam) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensor kedekatan (proximity): induktif (target logam) dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada sensor kedekatan (proximity): induktif (target logam), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensor kedekatan (proximity): induktif (target logam) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensor kedekatan (proximity): induktif (target logam) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik sensor kedekatan (proximity): induktif (target logam) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensor kedekatan (proximity): induktif (target logam) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching; Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata; Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, istilah sensing distance, hysteresis, frekuensi switching meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hubungan dasar istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada istilah sensing distance, hysteresis, frekuensi switching ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (strain gauge: faktor gauge ±2 untuk foil logam); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada istilah sensing distance, hysteresis, frekuensi switching ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan-balik tertutup; stepper umumnya terbuka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Pada akhir subbab, pembaca sanggup membedakan istilah sensing distance dari hysteresis dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada istilah sensing distance, hysteresis, frekuensi switching ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (strain gauge: faktor gauge ±2 untuk foil logam); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok istilah sensing distance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (istilah sensing distance; hysteresis; frekuensi switching) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Pada akhir subbab, pembaca sanggup membedakan istilah sensing distance dari hysteresis dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — istilah sensing distance; hysteresis; frekuensi switching — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Sintesis sementara mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok istilah sensing distance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — istilah sensing distance; hysteresis; frekuensi switching — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar output NPN/PNP, NO/NC". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pertanyaan terbuka seputar output NPN/PNP, NO/NC</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC; Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC; Penerapan output NPN/PNP, NO/NC pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar output NPN/PNP, NO/NC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian pertanyaan terbuka seputar output NPN/PNP, NO/NC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian output NPN/PNP dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar output NPN/PNP, NO/NC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar output NPN/PNP, NO/NC yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, output NPN/PNP, NO/NC meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar output NPN/PNP, NO/NC. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian pertanyaan terbuka seputar output NPN/PNP, NO/NC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok hubungan dasar output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar output NPN/PNP, NO/NC yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada output NPN/PNP, NO/NC ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (strain gauge: faktor gauge ±2 untuk foil logam); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian pertanyaan terbuka seputar output NPN/PNP, NO/NC. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung output NPN/PNP pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: output NPN/PNP, NO/NC dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar output NPN/PNP, NO/NC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada output NPN/PNP, NO/NC bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal output NPN/PNP, NO/NC dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar output NPN/PNP, NO/NC diambil kasus yang memuat output NPN/PNP, lalu output NPN/PNP, NO/NC dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data output NPN/PNP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga output NPN/PNP, NO/NC harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC") dan subbab berikutnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan output NPN/PNP, NO/NC pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar output NPN/PNP, NO/NC dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan output NPN/PNP, NO/NC pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian pertanyaan terbuka seputar output NPN/PNP, NO/NC. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan output NPN/PNP dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") dan subbab berikutnya ("Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada output NPN/PNP, NO/NC rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian pertanyaan terbuka seputar output NPN/PNP, NO/NC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok output NPN/PNP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai output NPN/PNP dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: output NPN/PNP, NO/NC dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar output NPN/PNP, NO/NC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada output NPN/PNP, NO/NC bertumpu pada pakem kelompok ini: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal output NPN/PNP, NO/NC dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar output NPN/PNP, NO/NC diambil kasus yang memuat output NPN/PNP, lalu output NPN/PNP, NO/NC dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data output NPN/PNP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga output NPN/PNP, NO/NC harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan output NPN/PNP, NO/NC pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar output NPN/PNP, NO/NC untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan di sini jenis, output, dan pemasangannya". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar output NPN/PNP, NO/NC dengan pakem strain gauge: faktor gauge ±2 untuk foil logam; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada output NPN/PNP, NO/NC, kekeliruan khas pembaca adalah tertukar antara output NPN/PNP dan NO/NC, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan di sini jenis, output, dan pemasangannya</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya; Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya; Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya; Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan di sini jenis, output, dan pemasangannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini jenis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok hubungan dasar di sini jenis pada subbab ini</li>
    <li>Pokok output pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini jenis, output, dan pemasangannya sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini jenis, output, dan pemasangannya diringkas oleh pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini jenis, output, dan pemasangannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini jenis dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada di sini jenis, output, dan pemasangannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini jenis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini jenis, output, dan pemasangannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini jenis, output, dan pemasangannya meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini jenis, output, dan pemasangannya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada di sini jenis, output, dan pemasangannya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung di sini jenis pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini jenis, output, dan pemasangannya sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini jenis, output, dan pemasangannya diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini jenis, output, dan pemasangannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini jenis dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada di sini jenis, output, dan pemasangannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini jenis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini jenis, output, dan pemasangannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini jenis, output, dan pemasangannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Pada akhir subbab, pembaca sanggup membedakan di sini jenis dari output dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok kegagalan model di sini jenis pada subbab ini</li>
    <li>Pokok output pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — di sini jenis; output; dan pemasangannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan di sini jenis, output, dan pemasangannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan di sini jenis, output, dan pemasangannya dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini jenis dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Pembaca dikenalkan pada kosakata pokoknya — di sini jenis; output; dan pemasangannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan di sini jenis, output, dan pemasangannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan di sini jenis, output, dan pemasangannya dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini jenis, output, dan pemasangannya, kekeliruan khas pembaca adalah tertukar antara di sini jenis dan output, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini jenis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini jenis dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini jenis, output, dan pemasangannya sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini jenis, output, dan pemasangannya diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini jenis, output, dan pemasangannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini jenis dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada di sini jenis, output, dan pemasangannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini jenis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini jenis, output, dan pemasangannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Sintesis sementara mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini jenis, output, dan pemasangannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini jenis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini jenis dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini jenis, output, dan pemasangannya sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini jenis, output, dan pemasangannya diringkas oleh pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini jenis, output, dan pemasangannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini jenis dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada di sini jenis, output, dan pemasangannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini jenis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini jenis, output, dan pemasangannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan di sini jenis, output, dan pemasangannya untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini jenis, output, dan pemasangannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah; Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata; Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam); Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sensor kedekatan (proximity): induktif (target logam) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensor kedekatan (proximity): induktif (target logam) sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (sensor kedekatan (proximity): induktif (target logam)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensor kedekatan (proximity): induktif (target logam) diringkas oleh pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensor kedekatan (proximity): induktif (target logam) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensor kedekatan (proximity): induktif (target logam) dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada sensor kedekatan (proximity): induktif (target logam), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensor kedekatan (proximity): induktif (target logam) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensor kedekatan (proximity): induktif (target logam) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sensor kedekatan (proximity): induktif (target logam) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Ke depan, hasilnya diteruskan ke "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensor kedekatan (proximity): induktif (target logam) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sensor kedekatan (proximity): induktif (target logam) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Pada akhir subbab, pembaca sanggup membedakan sensor kedekatan (proximity): induktif (target logam) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensor kedekatan (proximity): induktif (target logam) sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — sensor kedekatan (proximity): induktif (target logam) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensor kedekatan (proximity): induktif (target logam) diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensor kedekatan (proximity): induktif (target logam) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensor kedekatan (proximity): induktif (target logam) dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada sensor kedekatan (proximity): induktif (target logam), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensor kedekatan (proximity): induktif (target logam) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensor kedekatan (proximity): induktif (target logam) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensor kedekatan (proximity): induktif (target logam) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sensor kedekatan (proximity): induktif (target logam) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam) dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensor kedekatan (proximity): induktif (target logam) dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensor kedekatan (proximity): induktif (target logam) bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensor kedekatan (proximity): induktif (target logam) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) diambil kasus yang memuat sensor kedekatan (proximity): induktif (target logam), lalu sensor kedekatan (proximity): induktif (target logam) dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensor kedekatan (proximity): induktif (target logam) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensor kedekatan (proximity): induktif (target logam) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sensor kedekatan (proximity): induktif (target logam), kekeliruan khas pembaca adalah tertukar antara sensor kedekatan (proximity): induktif (target logam) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensor kedekatan (proximity): induktif (target logam) dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — sensor kedekatan (proximity): induktif (target logam) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensor kedekatan (proximity): induktif (target logam) bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensor kedekatan (proximity): induktif (target logam) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) diambil kasus yang memuat sensor kedekatan (proximity): induktif (target logam), lalu sensor kedekatan (proximity): induktif (target logam) dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensor kedekatan (proximity): induktif (target logam) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensor kedekatan (proximity): induktif (target logam) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensor kedekatan (proximity): induktif (target logam) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam) dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensor kedekatan (proximity): induktif (target logam) sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensor kedekatan (proximity): induktif (target logam) diringkas oleh pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensor kedekatan (proximity): induktif (target logam) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensor kedekatan (proximity): induktif (target logam) dari awal sampai akhir: rumusan soal, penerapan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi pada sensor kedekatan (proximity): induktif (target logam), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensor kedekatan (proximity): induktif (target logam) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensor kedekatan (proximity): induktif (target logam) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) untuk dipakai pada bab berikutnya, "Keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensor kedekatan (proximity): induktif (target logam) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam); Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah; Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensor kedekatan (proximity): induktif (target logam) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sensor kedekatan (proximity): induktif (target logam) dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (sensor kedekatan (proximity): induktif (target logam)) diurai lebih dulu, sebab kekeliruan pada keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sensor kedekatan (proximity): induktif (target logam) meletakkan bekal bagi seluruh rangkaian keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan sensor kedekatan (proximity): induktif (target logam) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar sensor kedekatan (proximity): induktif (target logam) pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensor kedekatan (proximity): induktif (target logam) sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — sensor kedekatan (proximity): induktif (target logam) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensor kedekatan (proximity): induktif (target logam) diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensor kedekatan (proximity): induktif (target logam) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensor kedekatan (proximity): induktif (target logam) dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada sensor kedekatan (proximity): induktif (target logam), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensor kedekatan (proximity): induktif (target logam) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensor kedekatan (proximity): induktif (target logam) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensor kedekatan (proximity): induktif (target logam) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sensor kedekatan (proximity): induktif (target logam) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensor kedekatan (proximity): induktif (target logam) sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensor kedekatan (proximity): induktif (target logam) diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensor kedekatan (proximity): induktif (target logam) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensor kedekatan (proximity): induktif (target logam) dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada sensor kedekatan (proximity): induktif (target logam), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensor kedekatan (proximity): induktif (target logam) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensor kedekatan (proximity): induktif (target logam) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensor kedekatan (proximity): induktif (target logam) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sensor kedekatan (proximity): induktif (target logam) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensor kedekatan (proximity): induktif (target logam) dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (sensor kedekatan (proximity): induktif (target logam)) diurai lebih dulu, sebab kekeliruan pada keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensor kedekatan (proximity): induktif (target logam) bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensor kedekatan (proximity): induktif (target logam) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini diambil kasus yang memuat sensor kedekatan (proximity): induktif (target logam), lalu sensor kedekatan (proximity): induktif (target logam) dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensor kedekatan (proximity): induktif (target logam) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensor kedekatan (proximity): induktif (target logam) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sensor kedekatan (proximity): induktif (target logam), kekeliruan khas pembaca adalah tertukar antara sensor kedekatan (proximity): induktif (target logam) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam) dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensor kedekatan (proximity): induktif (target logam), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — sensor kedekatan (proximity): induktif (target logam) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensor kedekatan (proximity): induktif (target logam).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini yang memuat sensor kedekatan (proximity): induktif (target logam): diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada sensor kedekatan (proximity): induktif (target logam) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensor kedekatan (proximity): induktif (target logam) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensor kedekatan (proximity): induktif (target logam), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sensor kedekatan (proximity): induktif (target logam) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensor kedekatan (proximity): induktif (target logam) secara tepat dalam rangkaian keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sensor kedekatan (proximity): induktif (target logam) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam) dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensor kedekatan (proximity): induktif (target logam) dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — sensor kedekatan (proximity): induktif (target logam) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensor kedekatan (proximity): induktif (target logam) bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensor kedekatan (proximity): induktif (target logam) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini diambil kasus yang memuat sensor kedekatan (proximity): induktif (target logam), lalu sensor kedekatan (proximity): induktif (target logam) dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensor kedekatan (proximity): induktif (target logam) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensor kedekatan (proximity): induktif (target logam) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)" sebagai bekal masuk; tanpa bekal itu, sensor kedekatan (proximity): induktif (target logam) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching; Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah; Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching; Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hubungan dasar istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (istilah sensing distance; hysteresis; frekuensi switching) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, istilah sensing distance, hysteresis, frekuensi switching meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Ke depan, hasilnya diteruskan ke "Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada istilah sensing distance, hysteresis, frekuensi switching ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (karakteristik statis: linearitas, histeresis, resolusi, sensitivitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil istilah sensing distance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Pembaca dikenalkan pada kosakata pokoknya — istilah sensing distance; hysteresis; frekuensi switching — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dengan pakem strain gauge: faktor gauge ±2 untuk foil logam; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada istilah sensing distance, hysteresis, frekuensi switching, kekeliruan khas pembaca adalah tertukar antara istilah sensing distance dan hysteresis, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Pada akhir subbab, pembaca sanggup membedakan istilah sensing distance dari hysteresis dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung istilah sensing distance pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (istilah sensing distance; hysteresis; frekuensi switching) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") dan subbab berikutnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — istilah sensing distance; hysteresis; frekuensi switching — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dengan pakem servo berumpan-balik tertutup; stepper umumnya terbuka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada istilah sensing distance, hysteresis, frekuensi switching, kekeliruan khas pembaca adalah tertukar antara istilah sensing distance dan hysteresis, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Pada akhir subbab, pembaca sanggup membedakan istilah sensing distance dari hysteresis dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Unsur istilah yang menyusunnya (istilah sensing distance; hysteresis; frekuensi switching) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada istilah sensing distance, hysteresis, frekuensi switching rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada istilah sensing distance, hysteresis, frekuensi switching ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching untuk dipakai pada bab berikutnya, "Pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian pemilihan terhadap target, lingkungan, dan kecepatan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan; Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan; Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pemilihan terhadap target, lingkungan, dan kecepatan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemilihan terhadap target, lingkungan, dan kecepatan secara tepat dalam rangkaian pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Pada akhir subbab, pembaca sanggup membedakan pemilihan terhadap target dari lingkungan dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pemilihan terhadap target dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Pokok dan kecepatan pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemilihan terhadap target, lingkungan, dan kecepatan dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Istilah penyusunnya — pemilihan terhadap target; lingkungan; dan kecepatan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemilihan terhadap target, lingkungan, dan kecepatan bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemilihan terhadap target, lingkungan, dan kecepatan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan diambil kasus yang memuat pemilihan terhadap target, lalu pemilihan terhadap target, lingkungan, dan kecepatan dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemilihan terhadap target dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemilihan terhadap target, lingkungan, dan kecepatan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pemilihan terhadap target, lingkungan, dan kecepatan meletakkan bekal bagi seluruh rangkaian pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemilihan terhadap target, lingkungan, dan kecepatan secara tepat dalam rangkaian pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemilihan terhadap target tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok hubungan dasar pemilihan terhadap target pada subbab ini</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemilihan terhadap target, lingkungan, dan kecepatan sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — pemilihan terhadap target; lingkungan; dan kecepatan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemilihan terhadap target, lingkungan, dan kecepatan diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemilihan terhadap target, lingkungan, dan kecepatan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemilihan terhadap target dari awal sampai akhir: rumusan soal, penerapan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi pada pemilihan terhadap target, lingkungan, dan kecepatan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemilihan terhadap target yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemilihan terhadap target, lingkungan, dan kecepatan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian pemilihan terhadap target, lingkungan, dan kecepatan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pemilihan terhadap target, lingkungan, dan kecepatan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pemilihan terhadap target, lingkungan, dan kecepatan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemilihan terhadap target, lingkungan, dan kecepatan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pemilihan terhadap target, lingkungan, dan kecepatan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemilihan terhadap target, lingkungan, dan kecepatan secara tepat dalam rangkaian pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemilihan terhadap target dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pemilihan terhadap target pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemilihan terhadap target, lingkungan, dan kecepatan dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (pemilihan terhadap target; lingkungan; dan kecepatan) diurai lebih dulu, sebab kekeliruan pada pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemilihan terhadap target, lingkungan, dan kecepatan bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemilihan terhadap target, lingkungan, dan kecepatan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan diambil kasus yang memuat pemilihan terhadap target, lalu pemilihan terhadap target, lingkungan, dan kecepatan dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemilihan terhadap target dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemilihan terhadap target, lingkungan, dan kecepatan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan") dan subbab berikutnya ("Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan" sebagai bekal masuk; tanpa bekal itu, pemilihan terhadap target, lingkungan, dan kecepatan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemilihan terhadap target, lingkungan, dan kecepatan secara tepat dalam rangkaian pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemilihan terhadap target dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pemilihan terhadap target dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Pokok dan kecepatan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemilihan terhadap target, lingkungan, dan kecepatan sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — pemilihan terhadap target; lingkungan; dan kecepatan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemilihan terhadap target, lingkungan, dan kecepatan diringkas oleh pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemilihan terhadap target, lingkungan, dan kecepatan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemilihan terhadap target dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada pemilihan terhadap target, lingkungan, dan kecepatan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemilihan terhadap target yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemilihan terhadap target, lingkungan, dan kecepatan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan" sebagai bekal masuk; tanpa bekal itu, pemilihan terhadap target, lingkungan, dan kecepatan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemilihan terhadap target, lingkungan, dan kecepatan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pemilihan terhadap target, lingkungan, dan kecepatan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemilihan terhadap target, lingkungan, dan kecepatan secara tepat dalam rangkaian pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemilihan terhadap target — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok kegagalan model pemilihan terhadap target pada subbab ini</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemilihan terhadap target, lingkungan, dan kecepatan dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (pemilihan terhadap target; lingkungan; dan kecepatan) diurai lebih dulu, sebab kekeliruan pada pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemilihan terhadap target, lingkungan, dan kecepatan bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemilihan terhadap target, lingkungan, dan kecepatan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan diambil kasus yang memuat pemilihan terhadap target, lalu pemilihan terhadap target, lingkungan, dan kecepatan dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemilihan terhadap target dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemilihan terhadap target, lingkungan, dan kecepatan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Ruang subbab sebelumnya ("Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pemilihan terhadap target, lingkungan, dan kecepatan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pemilihan terhadap target, lingkungan, dan kecepatan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemilihan terhadap target, lingkungan, dan kecepatan secara tepat dalam rangkaian pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemilihan terhadap target — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemilihan terhadap target dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Pokok dan kecepatan pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemilihan terhadap target, lingkungan, dan kecepatan sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Unsur istilah yang menyusunnya (pemilihan terhadap target; lingkungan; dan kecepatan) diurai lebih dulu, sebab kekeliruan pada pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemilihan terhadap target, lingkungan, dan kecepatan diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemilihan terhadap target, lingkungan, dan kecepatan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemilihan terhadap target dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan-balik tertutup; stepper umumnya terbuka pada pemilihan terhadap target, lingkungan, dan kecepatan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemilihan terhadap target yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemilihan terhadap target, lingkungan, dan kecepatan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan" sebagai bekal masuk; tanpa bekal itu, pemilihan terhadap target, lingkungan, dan kecepatan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan untuk dipakai pada bab berikutnya, "Model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemilihan terhadap target, lingkungan, dan kecepatan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching; Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching; Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching; Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil istilah sensing distance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hubungan dasar istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, istilah sensing distance, hysteresis, frekuensi switching meletakkan bekal bagi seluruh rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada istilah sensing distance, hysteresis, frekuensi switching rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Pada akhir subbab, pembaca sanggup membedakan istilah sensing distance dari hysteresis dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung istilah sensing distance pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (istilah sensing distance; hysteresis; frekuensi switching) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan-balik tertutup; stepper umumnya terbuka diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok kegagalan model istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (istilah sensing distance; hysteresis; frekuensi switching) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan-balik tertutup; stepper umumnya terbuka pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil istilah sensing distance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada istilah sensing distance, hysteresis, frekuensi switching rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok istilah sensing distance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok istilah sensing distance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok istilah sensing distance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: istilah sensing distance, hysteresis, frekuensi switching dipahami mengikuti pakem kelompok Sensor dan Aktuator — karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Unsur istilah yang menyusunnya (istilah sensing distance; hysteresis; frekuensi switching) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada istilah sensing distance, hysteresis, frekuensi switching bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal istilah sensing distance, hysteresis, frekuensi switching dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching diambil kasus yang memuat istilah sensing distance, lalu istilah sensing distance, hysteresis, frekuensi switching dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data istilah sensing distance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga istilah sensing distance, hysteresis, frekuensi switching harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching untuk dipakai pada bab berikutnya, "Keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada istilah sensing distance, hysteresis, frekuensi switching, kekeliruan khas pembaca adalah tertukar antara istilah sensing distance dan hysteresis, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar output NPN/PNP, NO/NC; Mekanisme output NPN/PNP, NO/NC langkah demi langkah; Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC; Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, output NPN/PNP, NO/NC meletakkan bekal bagi seluruh rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme output NPN/PNP, NO/NC langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada output NPN/PNP, NO/NC rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme output NPN/PNP, NO/NC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC") dan subbab berikutnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada output NPN/PNP, NO/NC rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme output NPN/PNP, NO/NC langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") dan subbab berikutnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada output NPN/PNP, NO/NC ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (aktuator mengubah sinyal kendali menjadi gerak mekanik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: output NPN/PNP, NO/NC dipahami mengikuti pakem kelompok Sensor dan Aktuator — RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada output NPN/PNP, NO/NC bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal output NPN/PNP, NO/NC dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini diambil kasus yang memuat output NPN/PNP, lalu output NPN/PNP, NO/NC dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data output NPN/PNP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga output NPN/PNP, NO/NC harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") dan subbab berikutnya ("Sintesis sementara mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini dengan pakem servo berumpan-balik tertutup; stepper umumnya terbuka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada output NPN/PNP, NO/NC, kekeliruan khas pembaca adalah tertukar antara output NPN/PNP dan NO/NC, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: output NPN/PNP, NO/NC dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada output NPN/PNP, NO/NC bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal output NPN/PNP, NO/NC dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini diambil kasus yang memuat output NPN/PNP, lalu output NPN/PNP, NO/NC dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data output NPN/PNP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga output NPN/PNP, NO/NC harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya; Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah; Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata; Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Pada akhir subbab, pembaca sanggup membedakan di sini jenis dari output dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok hubungan dasar di sini jenis pada subbab ini</li>
    <li>Pokok output pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Ruang subbab berikutnya ("Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini jenis, output, dan pemasangannya meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Ke depan, hasilnya diteruskan ke "Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini jenis, output, dan pemasangannya, kekeliruan khas pembaca adalah tertukar antara di sini jenis dan output, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Pada akhir subbab, pembaca sanggup membedakan di sini jenis dari output dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya langkah demi langkah pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini jenis, output, dan pemasangannya, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — di sini jenis; output; dan pemasangannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini jenis, output, dan pemasangannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini jenis, output, dan pemasangannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya yang memuat di sini jenis: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan-balik tertutup; stepper umumnya terbuka diterapkan pada di sini jenis, output, dan pemasangannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini jenis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini jenis, output, dan pemasangannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini jenis, output, dan pemasangannya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Pada akhir subbab, pembaca sanggup membedakan di sini jenis dari output dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada kasus nyata pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — di sini jenis; output; dan pemasangannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini jenis, output, dan pemasangannya, kekeliruan khas pembaca adalah tertukar antara di sini jenis dan output, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — di sini jenis; output; dan pemasangannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Pada akhir subbab, pembaca sanggup membedakan di sini jenis dari output dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini jenis, output, dan pemasangannya sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — di sini jenis; output; dan pemasangannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini jenis, output, dan pemasangannya diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini jenis, output, dan pemasangannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini jenis dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada di sini jenis, output, dan pemasangannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini jenis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini jenis, output, dan pemasangannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini jenis, output, dan pemasangannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — di sini jenis; output; dan pemasangannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Sintesis sementara mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dengan pakem strain gauge: faktor gauge ±2 untuk foil logam; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini jenis, output, dan pemasangannya, kekeliruan khas pembaca adalah tertukar antara di sini jenis dan output, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini jenis, output, dan pemasangannya, dibaca persis dalam pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini jenis, output, dan pemasangannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini jenis, output, dan pemasangannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya yang memuat di sini jenis: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada di sini jenis, output, dan pemasangannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini jenis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini jenis, output, dan pemasangannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya untuk dipakai pada bab berikutnya, "Output NPN/PNP, NO/NC". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Output NPN/PNP, NO/NC</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini; Mekanisme output NPN/PNP, NO/NC langkah demi langkah; Penerapan output NPN/PNP, NO/NC pada kasus nyata; Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan output NPN/PNP, NO/NC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian output NPN/PNP, NO/NC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di output NPN/PNP, NO/NC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang output NPN/PNP, NO/NC yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, output NPN/PNP, NO/NC meletakkan bekal bagi seluruh rangkaian output NPN/PNP, NO/NC. Ke depan, hasilnya diteruskan ke "Mekanisme output NPN/PNP, NO/NC langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme output NPN/PNP, NO/NC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian output NPN/PNP, NO/NC. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam output NPN/PNP, NO/NC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada output NPN/PNP, NO/NC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan output NPN/PNP, NO/NC pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada output NPN/PNP, NO/NC rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam output NPN/PNP, NO/NC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan output NPN/PNP, NO/NC pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian output NPN/PNP, NO/NC. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam output NPN/PNP, NO/NC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada kasus nyata pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada output NPN/PNP, NO/NC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme output NPN/PNP, NO/NC langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada output NPN/PNP, NO/NC rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam output NPN/PNP, NO/NC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem strain gauge: faktor gauge ±2 untuk foil logam, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian output NPN/PNP, NO/NC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam output NPN/PNP, NO/NC</li>
    <li>Pokok kegagalan model output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di output NPN/PNP, NO/NC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang output NPN/PNP, NO/NC yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan output NPN/PNP, NO/NC pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian output NPN/PNP, NO/NC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di output NPN/PNP, NO/NC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian output NPN/PNP, NO/NC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok output NPN/PNP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam output NPN/PNP, NO/NC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait output NPN/PNP, NO/NC") dan subbab berikutnya ("Sintesis sementara mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian output NPN/PNP, NO/NC. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam output NPN/PNP, NO/NC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada output NPN/PNP, NO/NC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang output NPN/PNP, NO/NC yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal output NPN/PNP, NO/NC untuk dipakai pada bab berikutnya, "Teknik analisis terkait di sini jenis, output, dan pemasangannya". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teknik analisis terkait di sini jenis, output, dan pemasangannya</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya; Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya; Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya; Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait di sini jenis, output, dan pemasangannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian teknik analisis terkait di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung di sini jenis pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — di sini jenis; output; dan pemasangannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini jenis, output, dan pemasangannya meletakkan bekal bagi seluruh rangkaian teknik analisis terkait di sini jenis, output, dan pemasangannya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait di sini jenis, output, dan pemasangannya dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian teknik analisis terkait di sini jenis, output, dan pemasangannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini jenis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini jenis, output, dan pemasangannya, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini jenis, output, dan pemasangannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini jenis, output, dan pemasangannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait di sini jenis, output, dan pemasangannya yang memuat di sini jenis: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada di sini jenis, output, dan pemasangannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini jenis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini jenis, output, dan pemasangannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini jenis, output, dan pemasangannya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder inkremental menghitung pulsa; absolut membaca kode posisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian teknik analisis terkait di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait di sini jenis, output, dan pemasangannya dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini jenis, output, dan pemasangannya, kekeliruan khas pembaca adalah tertukar antara di sini jenis dan output, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian teknik analisis terkait di sini jenis, output, dan pemasangannya. Pada akhir subbab, pembaca sanggup membedakan di sini jenis dari output dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait di sini jenis, output, dan pemasangannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Unsur istilah yang menyusunnya (di sini jenis; output; dan pemasangannya) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait di sini jenis, output, dan pemasangannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Sintesis sementara mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai di sini jenis, output, dan pemasangannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait di sini jenis, output, dan pemasangannya dengan pakem servo berumpan-balik tertutup; stepper umumnya terbuka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini jenis, output, dan pemasangannya secara tepat dalam rangkaian teknik analisis terkait di sini jenis, output, dan pemasangannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini jenis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini jenis, output, dan pemasangannya dipahami mengikuti pakem kelompok Sensor dan Aktuator — karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — di sini jenis; output; dan pemasangannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini jenis, output, dan pemasangannya bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini jenis, output, dan pemasangannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait di sini jenis, output, dan pemasangannya diambil kasus yang memuat di sini jenis, lalu di sini jenis, output, dan pemasangannya dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini jenis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini jenis, output, dan pemasangannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya" sebagai bekal masuk; tanpa bekal itu, di sini jenis, output, dan pemasangannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait di sini jenis, output, dan pemasangannya untuk dipakai pada bab berikutnya, "Istilah sensing distance, hysteresis, frekuensi switching". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait di sini jenis, output, dan pemasangannya dengan pakem servo berumpan-balik tertutup; stepper umumnya terbuka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini; Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah; Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching; Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian istilah sensing distance, hysteresis, frekuensi switching. Pada akhir subbab, pembaca sanggup membedakan istilah sensing distance dari hysteresis dan memilih pendekatan yang tepat untuk masing-masing di dalam istilah sensing distance, hysteresis, frekuensi switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — istilah sensing distance; hysteresis; frekuensi switching — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di istilah sensing distance, hysteresis, frekuensi switching, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab berikutnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, istilah sensing distance, hysteresis, frekuensi switching meletakkan bekal bagi seluruh rangkaian istilah sensing distance, hysteresis, frekuensi switching. Ke depan, hasilnya diteruskan ke "Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian istilah sensing distance, hysteresis, frekuensi switching. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai istilah sensing distance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada istilah sensing distance, hysteresis, frekuensi switching ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (karakteristik statis: linearitas, histeresis, resolusi, sensitivitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian istilah sensing distance, hysteresis, frekuensi switching. Pada akhir subbab, pembaca sanggup membedakan istilah sensing distance dari hysteresis dan memilih pendekatan yang tepat untuk masing-masing di dalam istilah sensing distance, hysteresis, frekuensi switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah istilah sensing distance, hysteresis, frekuensi switching, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks istilah sensing distance, hysteresis, frekuensi switching.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang istilah sensing distance, hysteresis, frekuensi switching yang memuat istilah sensing distance: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada istilah sensing distance, hysteresis, frekuensi switching baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada istilah sensing distance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada istilah sensing distance, hysteresis, frekuensi switching, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian istilah sensing distance, hysteresis, frekuensi switching. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil istilah sensing distance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — istilah sensing distance; hysteresis; frekuensi switching — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam istilah sensing distance, hysteresis, frekuensi switching. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada istilah sensing distance, hysteresis, frekuensi switching rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam istilah sensing distance, hysteresis, frekuensi switching. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan istilah sensing distance, hysteresis, frekuensi switching secara tepat dalam rangkaian istilah sensing distance, hysteresis, frekuensi switching. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok istilah sensing distance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti istilah sensing distance, hysteresis, frekuensi switching sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Pembaca dikenalkan pada kosakata pokoknya — istilah sensing distance; hysteresis; frekuensi switching — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di istilah sensing distance, hysteresis, frekuensi switching, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur istilah sensing distance, hysteresis, frekuensi switching diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi istilah sensing distance, hysteresis, frekuensi switching pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus istilah sensing distance dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada istilah sensing distance, hysteresis, frekuensi switching, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data istilah sensing distance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang istilah sensing distance, hysteresis, frekuensi switching dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching" sebagai bekal masuk; tanpa bekal itu, istilah sensing distance, hysteresis, frekuensi switching kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal istilah sensing distance, hysteresis, frekuensi switching untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan wiring 2-, 3-, 4-kawat". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil istilah sensing distance, hysteresis, frekuensi switching sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan wiring 2-, 3-, 4-kawat</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini; Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah; Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat; Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan wiring 2-, 3-, 4-kawat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wiring 2-, 3-, 4-kawat sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wiring 2-, 3-, 4-kawat diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wiring 2-, 3-, 4-kawat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wiring 2- dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada wiring 2-, 3-, 4-kawat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wiring 2- yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wiring 2-, 3-, 4-kawat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan wiring 2-, 3-, 4-kawat dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wiring 2-, 3-, 4-kawat meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ke depan, hasilnya diteruskan ke "Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wiring 2-, 3-, 4-kawat sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wiring 2- — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat langkah demi langkah pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wiring 2-, 3-, 4-kawat dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wiring 2-, 3-, 4-kawat bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wiring 2-, 3-, 4-kawat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan wiring 2-, 3-, 4-kawat diambil kasus yang memuat wiring 2-, lalu wiring 2-, 3-, 4-kawat dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wiring 2- dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wiring 2-, 3-, 4-kawat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan wiring 2-, 3-, 4-kawat dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wiring 2-, 3-, 4-kawat, kekeliruan khas pembaca adalah tertukar antara wiring 2- dan 4-kawat, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok kegagalan model wiring 2- pada subbab ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wiring 2-, 3-, 4-kawat sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (wiring 2-; 4-kawat) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan wiring 2-, 3-, 4-kawat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wiring 2-, 3-, 4-kawat diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wiring 2-, 3-, 4-kawat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wiring 2- dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada wiring 2-, 3-, 4-kawat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wiring 2- yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wiring 2-, 3-, 4-kawat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wiring 2-, 3-, 4-kawat sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wiring 2-, 3-, 4-kawat dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — wiring 2-; 4-kawat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wiring 2-, 3-, 4-kawat bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wiring 2-, 3-, 4-kawat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan wiring 2-, 3-, 4-kawat diambil kasus yang memuat wiring 2-, lalu wiring 2-, 3-, 4-kawat dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wiring 2- dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wiring 2-, 3-, 4-kawat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan wiring 2-, 3-, 4-kawat dengan pakem strain gauge: faktor gauge ±2 untuk foil logam; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wiring 2-, 3-, 4-kawat, kekeliruan khas pembaca adalah tertukar antara wiring 2- dan 4-kawat, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Pada akhir subbab, pembaca sanggup membedakan wiring 2- dari 4-kawat dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wiring 2-, 3-, 4-kawat sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (wiring 2-; 4-kawat) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan wiring 2-, 3-, 4-kawat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wiring 2-, 3-, 4-kawat diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wiring 2-, 3-, 4-kawat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wiring 2- dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada wiring 2-, 3-, 4-kawat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wiring 2- yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wiring 2-, 3-, 4-kawat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Sintesis sementara mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wiring 2-, 3-, 4-kawat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wiring 2-, 3-, 4-kawat sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wiring 2-, 3-, 4-kawat secara tepat dalam rangkaian contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wiring 2- dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wiring 2-, 3-, 4-kawat sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — wiring 2-; 4-kawat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan wiring 2-, 3-, 4-kawat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wiring 2-, 3-, 4-kawat diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wiring 2-, 3-, 4-kawat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wiring 2- dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada wiring 2-, 3-, 4-kawat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wiring 2- yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wiring 2-, 3-, 4-kawat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat" sebagai bekal masuk; tanpa bekal itu, wiring 2-, 3-, 4-kawat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan wiring 2-, 3-, 4-kawat untuk dipakai pada bab berikutnya, "Debounce dan proteksi noise. Sensor jarak dan proximity dalam". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wiring 2-, 3-, 4-kawat sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Debounce dan proteksi noise. Sensor jarak dan proximity dalam</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme debounce dan proteksi noise. Sensor jarak dan proximity dalam langkah demi langkah; Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam; Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam; Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme debounce dan proteksi noise. Sensor jarak dan proximity dalam langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan debounce dan proteksi noise. Sensor jarak dan proximity dalam secara tepat dalam rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Pada akhir subbab, pembaca sanggup membedakan debounce dari proteksi noise. Sensor jarak dan memilih pendekatan yang tepat untuk masing-masing di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — debounce; proteksi noise. Sensor jarak; proximity dalam — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di debounce dan proteksi noise. Sensor jarak dan proximity dalam, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur debounce dan proteksi noise. Sensor jarak dan proximity dalam diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi debounce dan proteksi noise. Sensor jarak dan proximity dalam pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus debounce dari awal sampai akhir: rumusan soal, penerapan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik pada debounce dan proteksi noise. Sensor jarak dan proximity dalam, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data debounce yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, debounce dan proteksi noise. Sensor jarak dan proximity dalam meletakkan bekal bagi seluruh rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada debounce dan proteksi noise. Sensor jarak dan proximity dalam rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem strain gauge: faktor gauge ±2 untuk foil logam, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan debounce dan proteksi noise. Sensor jarak dan proximity dalam secara tepat dalam rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Pada akhir subbab, pembaca sanggup membedakan debounce dari proteksi noise. Sensor jarak dan memilih pendekatan yang tepat untuk masing-masing di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung debounce pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah debounce dan proteksi noise. Sensor jarak dan proximity dalam, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (debounce; proteksi noise. Sensor jarak; proximity dalam) diurai lebih dulu, sebab kekeliruan pada debounce dan proteksi noise. Sensor jarak dan proximity dalam umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks debounce dan proteksi noise. Sensor jarak dan proximity dalam.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada debounce dan proteksi noise. Sensor jarak dan proximity dalam, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam yang memuat debounce: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada debounce dan proteksi noise. Sensor jarak dan proximity dalam baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada debounce diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada debounce dan proteksi noise. Sensor jarak dan proximity dalam, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Mekanisme debounce dan proteksi noise. Sensor jarak dan proximity dalam langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme debounce dan proteksi noise. Sensor jarak dan proximity dalam langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, debounce dan proteksi noise. Sensor jarak dan proximity dalam kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan debounce dan proteksi noise. Sensor jarak dan proximity dalam secara tepat dalam rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil debounce dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: debounce dan proteksi noise. Sensor jarak dan proximity dalam dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — debounce; proteksi noise. Sensor jarak; proximity dalam — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di debounce dan proteksi noise. Sensor jarak dan proximity dalam, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada debounce dan proteksi noise. Sensor jarak dan proximity dalam bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal debounce dan proteksi noise. Sensor jarak dan proximity dalam dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi debounce dan proteksi noise. Sensor jarak dan proximity dalam diambil kasus yang memuat debounce, lalu debounce dan proteksi noise. Sensor jarak dan proximity dalam dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data debounce dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga debounce dan proteksi noise. Sensor jarak dan proximity dalam harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam" sebagai bekal masuk; tanpa bekal itu, debounce dan proteksi noise. Sensor jarak dan proximity dalam kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan debounce dan proteksi noise. Sensor jarak dan proximity dalam dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada debounce dan proteksi noise. Sensor jarak dan proximity dalam, kekeliruan khas pembaca adalah tertukar antara debounce dan proteksi noise. Sensor jarak, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan debounce dan proteksi noise. Sensor jarak dan proximity dalam secara tepat dalam rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Pada akhir subbab, pembaca sanggup membedakan debounce dari proteksi noise. Sensor jarak dan memilih pendekatan yang tepat untuk masing-masing di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — debounce; proteksi noise. Sensor jarak; proximity dalam — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur debounce dan proteksi noise. Sensor jarak dan proximity dalam diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi debounce dan proteksi noise. Sensor jarak dan proximity dalam pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus debounce dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada debounce dan proteksi noise. Sensor jarak dan proximity dalam, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data debounce yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini debounce dan proteksi noise. Sensor jarak dan proximity dalam dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam" sebagai bekal masuk; tanpa bekal itu, debounce dan proteksi noise. Sensor jarak dan proximity dalam kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan debounce dan proteksi noise. Sensor jarak dan proximity dalam secara tepat dalam rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Pada akhir subbab, pembaca sanggup membedakan debounce dari proteksi noise. Sensor jarak dan memilih pendekatan yang tepat untuk masing-masing di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: debounce dan proteksi noise. Sensor jarak dan proximity dalam dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Istilah penyusunnya — debounce; proteksi noise. Sensor jarak; proximity dalam — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada debounce dan proteksi noise. Sensor jarak dan proximity dalam bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal debounce dan proteksi noise. Sensor jarak dan proximity dalam dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi debounce dan proteksi noise. Sensor jarak dan proximity dalam diambil kasus yang memuat debounce, lalu debounce dan proteksi noise. Sensor jarak dan proximity dalam dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data debounce dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga debounce dan proteksi noise. Sensor jarak dan proximity dalam harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam" sebagai bekal masuk; tanpa bekal itu, debounce dan proteksi noise. Sensor jarak dan proximity dalam kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan debounce dan proteksi noise. Sensor jarak dan proximity dalam dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan debounce dan proteksi noise. Sensor jarak dan proximity dalam secara tepat dalam rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok debounce tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — debounce; proteksi noise. Sensor jarak; proximity dalam — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur debounce dan proteksi noise. Sensor jarak dan proximity dalam diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi debounce dan proteksi noise. Sensor jarak dan proximity dalam pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus debounce dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada debounce dan proteksi noise. Sensor jarak dan proximity dalam, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data debounce yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Sintesis sementara mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam" sebagai bekal masuk; tanpa bekal itu, debounce dan proteksi noise. Sensor jarak dan proximity dalam kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan debounce dan proteksi noise. Sensor jarak dan proximity dalam secara tepat dalam rangkaian debounce dan proteksi noise. Sensor jarak dan proximity dalam. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil debounce dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: debounce dan proteksi noise. Sensor jarak dan proximity dalam dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — debounce; proteksi noise. Sensor jarak; proximity dalam — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di debounce dan proteksi noise. Sensor jarak dan proximity dalam, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada debounce dan proteksi noise. Sensor jarak dan proximity dalam bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal debounce dan proteksi noise. Sensor jarak dan proximity dalam dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi debounce dan proteksi noise. Sensor jarak dan proximity dalam diambil kasus yang memuat debounce, lalu debounce dan proteksi noise. Sensor jarak dan proximity dalam dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data debounce dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga debounce dan proteksi noise. Sensor jarak dan proximity dalam harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam" sebagai bekal masuk; tanpa bekal itu, debounce dan proteksi noise. Sensor jarak dan proximity dalam kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal debounce dan proteksi noise. Sensor jarak dan proximity dalam untuk dipakai pada bab berikutnya, "Model teoretis untuk output NPN/PNP, NO/NC". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan debounce dan proteksi noise. Sensor jarak dan proximity dalam dengan pakem servo berumpan-balik tertutup; stepper umumnya terbuka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Model teoretis untuk output NPN/PNP, NO/NC</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme output NPN/PNP, NO/NC langkah demi langkah; Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC; Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC; Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk output NPN/PNP, NO/NC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme output NPN/PNP, NO/NC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian model teoretis untuk output NPN/PNP, NO/NC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk output NPN/PNP, NO/NC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk output NPN/PNP, NO/NC yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, output NPN/PNP, NO/NC meletakkan bekal bagi seluruh rangkaian model teoretis untuk output NPN/PNP, NO/NC. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada output NPN/PNP, NO/NC ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder inkremental menghitung pulsa; absolut membaca kode posisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian model teoretis untuk output NPN/PNP, NO/NC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung output NPN/PNP pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: output NPN/PNP, NO/NC dipahami mengikuti pakem kelompok Sensor dan Aktuator — karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Pembaca dikenalkan pada kosakata pokoknya — output NPN/PNP; NO/NC — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk output NPN/PNP, NO/NC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada output NPN/PNP, NO/NC bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal output NPN/PNP, NO/NC dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk output NPN/PNP, NO/NC diambil kasus yang memuat output NPN/PNP, lalu output NPN/PNP, NO/NC dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data output NPN/PNP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga output NPN/PNP, NO/NC harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme output NPN/PNP, NO/NC langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk output NPN/PNP, NO/NC dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian model teoretis untuk output NPN/PNP, NO/NC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil output NPN/PNP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok kegagalan model output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk output NPN/PNP, NO/NC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") dan subbab berikutnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian model teoretis untuk output NPN/PNP, NO/NC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk output NPN/PNP, NO/NC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian model teoretis untuk output NPN/PNP, NO/NC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai output NPN/PNP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti output NPN/PNP, NO/NC sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk output NPN/PNP, NO/NC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur output NPN/PNP, NO/NC diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi output NPN/PNP, NO/NC pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus output NPN/PNP dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada output NPN/PNP, NO/NC, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data output NPN/PNP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang output NPN/PNP, NO/NC dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil output NPN/PNP, NO/NC sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada output NPN/PNP, NO/NC rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk output NPN/PNP, NO/NC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem strain gauge: faktor gauge ±2 untuk foil logam, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian model teoretis untuk output NPN/PNP, NO/NC. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk output NPN/PNP, NO/NC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah output NPN/PNP, NO/NC, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (output NPN/PNP; NO/NC) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk output NPN/PNP, NO/NC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks output NPN/PNP, NO/NC.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada output NPN/PNP, NO/NC, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk output NPN/PNP, NO/NC yang memuat output NPN/PNP: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada output NPN/PNP, NO/NC baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada output NPN/PNP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada output NPN/PNP, NO/NC, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") dan subbab berikutnya ("Sintesis sementara mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai output NPN/PNP, NO/NC", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan output NPN/PNP, NO/NC secara tepat dalam rangkaian model teoretis untuk output NPN/PNP, NO/NC. Pada akhir subbab, pembaca sanggup membedakan output NPN/PNP dari NO/NC dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk output NPN/PNP, NO/NC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: output NPN/PNP, NO/NC dipahami mengikuti pakem kelompok Sensor dan Aktuator — RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — output NPN/PNP; NO/NC — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk output NPN/PNP, NO/NC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada output NPN/PNP, NO/NC bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal output NPN/PNP, NO/NC dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk output NPN/PNP, NO/NC diambil kasus yang memuat output NPN/PNP, lalu output NPN/PNP, NO/NC dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data output NPN/PNP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga output NPN/PNP, NO/NC harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC" sebagai bekal masuk; tanpa bekal itu, output NPN/PNP, NO/NC kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk output NPN/PNP, NO/NC untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk output NPN/PNP, NO/NC dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder inkremental menghitung pulsa; absolut membaca kode posisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Sensor dan Aktuator. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (strain gauge: faktor gauge ±2 untuk foil logam); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>
