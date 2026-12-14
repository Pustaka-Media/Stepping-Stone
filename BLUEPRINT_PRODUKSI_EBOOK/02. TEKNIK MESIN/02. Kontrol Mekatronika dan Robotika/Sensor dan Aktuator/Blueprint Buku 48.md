<h1>Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</h1>

<h2>Daftar Bab Buku 48</h2>

<p><strong>Batas Cakupan:</strong> Kalibrasi: zero/span trimming, 5-titik kalibrasi, as-found/as-left, kalibrator (deadweight tester, mA source/process calibrator); drift, creep, histerisis dan penyebabnya; interval kalibrasi dan penelusuran (traceability) standar; loop check dan dokumentasi; keandalan: MTBF, failure mode (stuck-at, drift), fail-safe design — klasifikasi SIL (safety integrity level) dan SFF ada di Buku 22 (Kontrol Mekatronika dan Robotika); fail-safe design sensor; pemeliharaan dan penggantian; audit instrumentasi. Klasifikasi SIL (safety integrity level), SFF, dan analisis keselamatan ada di Buku 22 (Kontrol Mekatronika dan Robotika); di sini hanya keandalan, drift, dan kalibrasi sensor. TIDAK membahas metrologi laboratorium tingkat nasional dan sertifikasi instrumen primer (di luar cakupan seri ini), tidak membahas program kalibrasi terpadu perusahaan (milik rumpun Manajemen Perawatan dan RCM di Rekayasa Terapan dan Keandalan), dan tidak membahas keselamatan fungsional SIS lengkap (milik cabang Sistem Kendali dan Instrumentasi di bidang 04 KELISTRIKAN)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan-balik tertutup; stepper umumnya terbuka diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability untuk dipakai pada bab berikutnya, "Mekanisme di balik pemeliharaan dan penggantian". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme di balik pemeliharaan dan penggantian</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pemeliharaan dan penggantian; Mekanisme pemeliharaan dan penggantian langkah demi langkah; Batas keabsahan dan kegagalan model pemeliharaan dan penggantian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik pemeliharaan dan penggantian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian mekanisme di balik pemeliharaan dan penggantian. Pada akhir subbab, pembaca sanggup membedakan pemeliharaan dari penggantian dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik pemeliharaan dan penggantian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pemeliharaan dalam mekanisme di balik pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik pemeliharaan dan penggantian. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pemeliharaan dan penggantian meletakkan bekal bagi seluruh rangkaian mekanisme di balik pemeliharaan dan penggantian. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian mekanisme di balik pemeliharaan dan penggantian. Pada akhir subbab, pembaca sanggup membedakan pemeliharaan dari penggantian dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik pemeliharaan dan penggantian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik pemeliharaan dan penggantian</li>
    <li>Pokok hubungan dasar pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme pemeliharaan dan penggantian langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pemeliharaan dan penggantian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme pemeliharaan dan penggantian langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian mekanisme di balik pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pemeliharaan dalam mekanisme di balik pemeliharaan dan penggantian</li>
    <li>Pokok penggantian langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pemeliharaan dan penggantian") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pemeliharaan dan penggantian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik pemeliharaan dan penggantian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian mekanisme di balik pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik pemeliharaan dan penggantian</li>
    <li>Pokok kegagalan model pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pemeliharaan dan penggantian langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik pemeliharaan dan penggantian dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian mekanisme di balik pemeliharaan dan penggantian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemeliharaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pemeliharaan dalam mekanisme di balik pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pemeliharaan dan penggantian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik pemeliharaan dan penggantian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian mekanisme di balik pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pemeliharaan dalam mekanisme di balik pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian") dan subbab berikutnya ("Sintesis sementara mengenai pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik pemeliharaan dan penggantian dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian mekanisme di balik pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemeliharaan dalam mekanisme di balik pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik pemeliharaan dan penggantian untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan loop check dan dokumentasi". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Contoh penerapan gagasan loop check dan dokumentasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar loop check dan dokumentasi; Batas keabsahan dan kegagalan model loop check dan dokumentasi; Salah tafsir yang lazim mengenai loop check dan dokumentasi; Sejarah singkat pemahaman tentang loop check dan dokumentasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan loop check dan dokumentasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian contoh penerapan gagasan loop check dan dokumentasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop check dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan loop check dan dokumentasi</li>
    <li>Pokok hubungan dasar loop check pada subbab ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (loop check; dokumentasi) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan loop check dan dokumentasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan loop check dan dokumentasi diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan loop check dan dokumentasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop check dan dokumentasi meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan loop check dan dokumentasi. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan loop check dan dokumentasi dengan pakem strain gauge: faktor gauge ±2 untuk foil logam; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop check dan dokumentasi, kekeliruan khas pembaca adalah tertukar antara loop check dan dokumentasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian contoh penerapan gagasan loop check dan dokumentasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop check dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan loop check dan dokumentasi</li>
    <li>Pokok kegagalan model loop check pada subbab ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (loop check; dokumentasi) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan loop check dan dokumentasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan loop check dan dokumentasi diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan loop check dan dokumentasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop check dan dokumentasi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan loop check dan dokumentasi dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian contoh penerapan gagasan loop check dan dokumentasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop check tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai loop check dalam contoh penerapan gagasan loop check dan dokumentasi</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan loop check dan dokumentasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan loop check dan dokumentasi diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan loop check dan dokumentasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop check dan dokumentasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan loop check dan dokumentasi dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop check dan dokumentasi, kekeliruan khas pembaca adalah tertukar antara loop check dan dokumentasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian contoh penerapan gagasan loop check dan dokumentasi. Pada akhir subbab, pembaca sanggup membedakan loop check dari dokumentasi dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan loop check dan dokumentasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop check dalam contoh penerapan gagasan loop check dan dokumentasi</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop check dan dokumentasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan loop check dan dokumentasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop check dan dokumentasi diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop check dan dokumentasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop check dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada loop check dan dokumentasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop check yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop check dan dokumentasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan loop check dan dokumentasi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai loop check dan dokumentasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop check dan dokumentasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian contoh penerapan gagasan loop check dan dokumentasi. Pada akhir subbab, pembaca sanggup membedakan loop check dari dokumentasi dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan loop check dan dokumentasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan loop check dalam contoh penerapan gagasan loop check dan dokumentasi</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop check dan dokumentasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — loop check; dokumentasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan loop check dan dokumentasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop check dan dokumentasi diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop check dan dokumentasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop check dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada loop check dan dokumentasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop check yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop check dan dokumentasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan loop check dan dokumentasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan loop check dan dokumentasi untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar loop check dan dokumentasi". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop check dan dokumentasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loop check dan dokumentasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan loop check dan dokumentasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pertanyaan terbuka seputar loop check dan dokumentasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar loop check dan dokumentasi; Bukti, data, dan contoh pendukung loop check dan dokumentasi; Batas keabsahan dan kegagalan model loop check dan dokumentasi; Salah tafsir yang lazim mengenai loop check dan dokumentasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar loop check dan dokumentasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian pertanyaan terbuka seputar loop check dan dokumentasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop check tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar loop check dan dokumentasi</li>
    <li>Pokok hubungan dasar loop check pada subbab ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar loop check dan dokumentasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar loop check dan dokumentasi diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar loop check dan dokumentasi. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop check dan dokumentasi meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar loop check dan dokumentasi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar loop check dan dokumentasi dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop check dan dokumentasi, kekeliruan khas pembaca adalah tertukar antara loop check dan dokumentasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian pertanyaan terbuka seputar loop check dan dokumentasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop check tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar loop check dan dokumentasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loop check pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop check dan dokumentasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar loop check dan dokumentasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop check dan dokumentasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop check dan dokumentasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar loop check dan dokumentasi yang memuat loop check: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada loop check dan dokumentasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop check diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop check dan dokumentasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar loop check dan dokumentasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop check dan dokumentasi") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian pertanyaan terbuka seputar loop check dan dokumentasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop check — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar loop check dan dokumentasi</li>
    <li>Pokok kegagalan model loop check pada subbab ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar loop check dan dokumentasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar loop check dan dokumentasi diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar loop check dan dokumentasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loop check dan dokumentasi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar loop check dan dokumentasi dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian pertanyaan terbuka seputar loop check dan dokumentasi. Pada akhir subbab, pembaca sanggup membedakan loop check dari dokumentasi dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar loop check dan dokumentasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai loop check dalam pertanyaan terbuka seputar loop check dan dokumentasi</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — loop check; dokumentasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar loop check dan dokumentasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar loop check dan dokumentasi diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar loop check dan dokumentasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop check dan dokumentasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar loop check dan dokumentasi dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop check dan dokumentasi, kekeliruan khas pembaca adalah tertukar antara loop check dan dokumentasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian pertanyaan terbuka seputar loop check dan dokumentasi. Pada akhir subbab, pembaca sanggup membedakan loop check dari dokumentasi dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar loop check dan dokumentasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop check dalam pertanyaan terbuka seputar loop check dan dokumentasi</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop check dan dokumentasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (loop check; dokumentasi) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar loop check dan dokumentasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop check dan dokumentasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop check dan dokumentasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar loop check dan dokumentasi yang memuat loop check: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada loop check dan dokumentasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop check diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop check dan dokumentasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar loop check dan dokumentasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai loop check dan dokumentasi") dan subbab berikutnya ("Sintesis sementara mengenai loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian pertanyaan terbuka seputar loop check dan dokumentasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop check dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai loop check dalam pertanyaan terbuka seputar loop check dan dokumentasi</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop check dan dokumentasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar loop check dan dokumentasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop check dan dokumentasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop check dan dokumentasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar loop check dan dokumentasi yang memuat loop check: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada loop check dan dokumentasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop check diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop check dan dokumentasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar loop check dan dokumentasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar loop check dan dokumentasi untuk dipakai pada bab berikutnya, "Bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi; Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi; Sejarah singkat pemahaman tentang kalibrasi: zero/span trimming, 5-titik kalibrasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Pada akhir subbab, pembaca sanggup membedakan kalibrasi: zero/span trimming dari 5-titik kalibrasi dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kalibrasi: zero/span trimming dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kalibrasi: zero/span trimming, 5-titik kalibrasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (kalibrasi: zero/span trimming; 5-titik kalibrasi) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kalibrasi: zero/span trimming, 5-titik kalibrasi diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kalibrasi: zero/span trimming, 5-titik kalibrasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kalibrasi: zero/span trimming dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada kalibrasi: zero/span trimming, 5-titik kalibrasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kalibrasi: zero/span trimming yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kalibrasi: zero/span trimming, 5-titik kalibrasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kalibrasi: zero/span trimming, 5-titik kalibrasi meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kalibrasi: zero/span trimming tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kalibrasi: zero/span trimming pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Pada akhir subbab, pembaca sanggup membedakan kalibrasi: zero/span trimming dari 5-titik kalibrasi dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok kegagalan model kalibrasi: zero/span trimming pada subbab ini</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Unsur istilah yang menyusunnya (kalibrasi: zero/span trimming; 5-titik kalibrasi) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Pada akhir subbab, pembaca sanggup membedakan kalibrasi: zero/span trimming dari 5-titik kalibrasi dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kalibrasi: zero/span trimming dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kalibrasi: zero/span trimming, 5-titik kalibrasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — kalibrasi: zero/span trimming; 5-titik kalibrasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kalibrasi: zero/span trimming, 5-titik kalibrasi diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kalibrasi: zero/span trimming, 5-titik kalibrasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kalibrasi: zero/span trimming dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada kalibrasi: zero/span trimming, 5-titik kalibrasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kalibrasi: zero/span trimming yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kalibrasi: zero/span trimming, 5-titik kalibrasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kalibrasi: zero/span trimming — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (kalibrasi: zero/span trimming; 5-titik kalibrasi) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kalibrasi: zero/span trimming, 5-titik kalibrasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar keandalan: MTBF, failure mode (stuck-at, drift), fail-safe; Mekanisme keandalan: MTBF, failure mode (stuck-at, drift), fail-safe langkah demi langkah; Pertanyaan terbuka terkait keandalan: MTBF, failure mode (stuck-at, drift), fail-safe; Teknik pengukuran yang terkait dengan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Pada akhir subbab, pembaca sanggup membedakan keandalan: MTBF dari failure mode (stuck-at dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</li>
    <li>Pokok hubungan dasar keandalan: MTBF pada subbab ini</li>
    <li>Pokok failure mode (stuck-at pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (keandalan: MTBF; failure mode (stuck-at; drift)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe diambil kasus yang memuat keandalan: MTBF, lalu keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data keandalan: MTBF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga keandalan: MTBF, failure mode (stuck-at, drift), fail-safe harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Ruang subbab berikutnya ("Mekanisme keandalan: MTBF, failure mode (stuck-at, drift), fail-safe langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, keandalan: MTBF, failure mode (stuck-at, drift), fail-safe meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Ke depan, hasilnya diteruskan ke "Mekanisme keandalan: MTBF, failure mode (stuck-at, drift), fail-safe langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe, kekeliruan khas pembaca adalah tertukar antara keandalan: MTBF dan failure mode (stuck-at, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme keandalan: MTBF, failure mode (stuck-at, drift), fail-safe langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Pada akhir subbab, pembaca sanggup membedakan keandalan: MTBF dari failure mode (stuck-at dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme keandalan: MTBF dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</li>
    <li>Pokok failure mode (stuck-at pada subbab ini</li>
    <li>Pokok drift) pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keandalan: MTBF, failure mode (stuck-at, drift), fail-safe sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — keandalan: MTBF; failure mode (stuck-at; drift) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keandalan: MTBF, failure mode (stuck-at, drift), fail-safe diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keandalan: MTBF, failure mode (stuck-at, drift), fail-safe pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keandalan: MTBF dari awal sampai akhir: rumusan soal, penerapan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keandalan: MTBF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar keandalan: MTBF, failure mode (stuck-at, drift), fail-safe") dan subbab berikutnya ("Pertanyaan terbuka terkait keandalan: MTBF, failure mode (stuck-at, drift), fail-safe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar keandalan: MTBF, failure mode (stuck-at, drift), fail-safe" sebagai bekal masuk; tanpa bekal itu, keandalan: MTBF, failure mode (stuck-at, drift), fail-safe kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait keandalan: MTBF, failure mode (stuck-at, drift), fail-safe", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keandalan: MTBF, failure mode (stuck-at, drift), fail-safe sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keandalan: MTBF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait keandalan: MTBF dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</li>
    <li>Pokok failure mode (stuck-at pada subbab ini</li>
    <li>Pokok drift) pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dipahami mengikuti pakem kelompok Sensor dan Aktuator — karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — keandalan: MTBF; failure mode (stuck-at; drift) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe diambil kasus yang memuat keandalan: MTBF, lalu keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data keandalan: MTBF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga keandalan: MTBF, failure mode (stuck-at, drift), fail-safe harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme keandalan: MTBF, failure mode (stuck-at, drift), fail-safe langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme keandalan: MTBF, failure mode (stuck-at, drift), fail-safe langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, keandalan: MTBF, failure mode (stuck-at, drift), fail-safe kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok keandalan: MTBF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan keandalan: MTBF dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</li>
    <li>Pokok failure mode (stuck-at pada subbab ini</li>
    <li>Pokok drift) pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dipahami mengikuti pakem kelompok Sensor dan Aktuator — LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — keandalan: MTBF; failure mode (stuck-at; drift) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe diambil kasus yang memuat keandalan: MTBF, lalu keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data keandalan: MTBF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga keandalan: MTBF, failure mode (stuck-at, drift), fail-safe harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait keandalan: MTBF, failure mode (stuck-at, drift), fail-safe") dan subbab berikutnya ("Sintesis sementara mengenai keandalan: MTBF, failure mode (stuck-at, drift), fail-safe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait keandalan: MTBF, failure mode (stuck-at, drift), fail-safe" sebagai bekal masuk; tanpa bekal itu, keandalan: MTBF, failure mode (stuck-at, drift), fail-safe kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai keandalan: MTBF, failure mode (stuck-at, drift), fail-safe", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe, kekeliruan khas pembaca adalah tertukar antara keandalan: MTBF dan failure mode (stuck-at, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok keandalan: MTBF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai keandalan: MTBF dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe</li>
    <li>Pokok failure mode (stuck-at pada subbab ini</li>
    <li>Pokok drift) pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dipahami mengikuti pakem kelompok Sensor dan Aktuator — RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — keandalan: MTBF; failure mode (stuck-at; drift) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe bertumpu pada pakem kelompok ini: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe diambil kasus yang memuat keandalan: MTBF, lalu keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data keandalan: MTBF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga keandalan: MTBF, failure mode (stuck-at, drift), fail-safe harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan keandalan: MTBF, failure mode (stuck-at, drift), fail-safe" sebagai bekal masuk; tanpa bekal itu, keandalan: MTBF, failure mode (stuck-at, drift), fail-safe kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada fail-safe design sensor". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada keandalan: MTBF, failure mode (stuck-at, drift), fail-safe dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada fail-safe design sensor</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar fail-safe design sensor; Bukti, data, dan contoh pendukung fail-safe design sensor; Penerapan fail-safe design sensor pada kasus nyata; Batas keabsahan dan kegagalan model fail-safe design sensor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada fail-safe design sensor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian besaran dan hubungan kunci pada fail-safe design sensor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fail-safe design sensor — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada fail-safe design sensor</li>
    <li>Pokok hubungan dasar fail-safe design sensor pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fail-safe design sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (fail-safe design sensor) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada fail-safe design sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fail-safe design sensor diringkas oleh pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fail-safe design sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fail-safe design sensor dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada fail-safe design sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fail-safe design sensor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fail-safe design sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada fail-safe design sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fail-safe design sensor meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada fail-safe design sensor. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung fail-safe design sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fail-safe design sensor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fail-safe design sensor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada fail-safe design sensor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian besaran dan hubungan kunci pada fail-safe design sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fail-safe design sensor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada fail-safe design sensor</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fail-safe design sensor pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fail-safe design sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Unsur istilah yang menyusunnya (fail-safe design sensor) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada fail-safe design sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fail-safe design sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fail-safe design sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada fail-safe design sensor yang memuat fail-safe design sensor: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada fail-safe design sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fail-safe design sensor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fail-safe design sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada fail-safe design sensor. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fail-safe design sensor") dan subbab berikutnya ("Penerapan fail-safe design sensor pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fail-safe design sensor" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fail-safe design sensor pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan fail-safe design sensor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian besaran dan hubungan kunci pada fail-safe design sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fail-safe design sensor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fail-safe design sensor pada kasus nyata dalam besaran dan hubungan kunci pada fail-safe design sensor</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fail-safe design sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Istilah penyusunnya — fail-safe design sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada fail-safe design sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fail-safe design sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fail-safe design sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada fail-safe design sensor yang memuat fail-safe design sensor: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada fail-safe design sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fail-safe design sensor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fail-safe design sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada fail-safe design sensor. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fail-safe design sensor") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung fail-safe design sensor" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fail-safe design sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fail-safe design sensor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian besaran dan hubungan kunci pada fail-safe design sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fail-safe design sensor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada fail-safe design sensor</li>
    <li>Pokok kegagalan model fail-safe design sensor pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fail-safe design sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Unsur istilah yang menyusunnya (fail-safe design sensor) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada fail-safe design sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fail-safe design sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fail-safe design sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada fail-safe design sensor yang memuat fail-safe design sensor: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada fail-safe design sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fail-safe design sensor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fail-safe design sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada fail-safe design sensor. Ruang subbab sebelumnya ("Penerapan fail-safe design sensor pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fail-safe design sensor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fail-safe design sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian besaran dan hubungan kunci pada fail-safe design sensor. Pada akhir subbab, pembaca sanggup membedakan fail-safe design sensor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada fail-safe design sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fail-safe design sensor dalam besaran dan hubungan kunci pada fail-safe design sensor</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fail-safe design sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — fail-safe design sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada fail-safe design sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fail-safe design sensor bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fail-safe design sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada fail-safe design sensor diambil kasus yang memuat fail-safe design sensor, lalu fail-safe design sensor dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fail-safe design sensor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fail-safe design sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada fail-safe design sensor. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fail-safe design sensor" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada fail-safe design sensor untuk dipakai pada bab berikutnya, "Pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada fail-safe design sensor dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah; Bukti, data, dan contoh pendukung di sini hanya keandalan, drift, dan kalibrasi sensor; Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor; Sejarah singkat pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini hanya keandalan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme di sini hanya keandalan dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini hanya keandalan, drift, dan kalibrasi sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — di sini hanya keandalan; drift; dan kalibrasi sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini hanya keandalan, drift, dan kalibrasi sensor diringkas oleh pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini hanya keandalan, drift, dan kalibrasi sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini hanya keandalan dari awal sampai akhir: rumusan soal, penerapan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik pada di sini hanya keandalan, drift, dan kalibrasi sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini hanya keandalan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini hanya keandalan, drift, dan kalibrasi sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini hanya keandalan, drift, dan kalibrasi sensor meletakkan bekal bagi seluruh rangkaian pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini hanya keandalan, drift, dan kalibrasi sensor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada di sini hanya keandalan, drift, dan kalibrasi sensor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini hanya keandalan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung di sini hanya keandalan pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini hanya keandalan, drift, dan kalibrasi sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — di sini hanya keandalan; drift; dan kalibrasi sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini hanya keandalan, drift, dan kalibrasi sensor diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini hanya keandalan, drift, dan kalibrasi sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini hanya keandalan dari awal sampai akhir: rumusan soal, penerapan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi pada di sini hanya keandalan, drift, dan kalibrasi sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini hanya keandalan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini hanya keandalan, drift, dan kalibrasi sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini hanya keandalan, drift, dan kalibrasi sensor sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Pada akhir subbab, pembaca sanggup membedakan di sini hanya keandalan dari drift dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini hanya keandalan dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini hanya keandalan, drift, dan kalibrasi sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Pembaca dikenalkan pada kosakata pokoknya — di sini hanya keandalan; drift; dan kalibrasi sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini hanya keandalan, drift, dan kalibrasi sensor bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini hanya keandalan, drift, dan kalibrasi sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor diambil kasus yang memuat di sini hanya keandalan, lalu di sini hanya keandalan, drift, dan kalibrasi sensor dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini hanya keandalan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini hanya keandalan, drift, dan kalibrasi sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung di sini hanya keandalan, drift, dan kalibrasi sensor") dan subbab berikutnya ("Sejarah singkat pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini hanya keandalan, drift, dan kalibrasi sensor, kekeliruan khas pembaca adalah tertukar antara di sini hanya keandalan dan drift, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Pada akhir subbab, pembaca sanggup membedakan di sini hanya keandalan dari drift dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang di sini hanya keandalan dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini hanya keandalan, drift, dan kalibrasi sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — di sini hanya keandalan; drift; dan kalibrasi sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini hanya keandalan, drift, dan kalibrasi sensor bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini hanya keandalan, drift, dan kalibrasi sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor diambil kasus yang memuat di sini hanya keandalan, lalu di sini hanya keandalan, drift, dan kalibrasi sensor dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini hanya keandalan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini hanya keandalan, drift, dan kalibrasi sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini hanya keandalan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini hanya keandalan dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini hanya keandalan, drift, dan kalibrasi sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — di sini hanya keandalan; drift; dan kalibrasi sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini hanya keandalan, drift, dan kalibrasi sensor bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini hanya keandalan, drift, dan kalibrasi sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor diambil kasus yang memuat di sini hanya keandalan, lalu di sini hanya keandalan, drift, dan kalibrasi sensor dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini hanya keandalan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini hanya keandalan, drift, dan kalibrasi sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor") dan subbab berikutnya ("Sintesis sementara mengenai di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini hanya keandalan, drift, dan kalibrasi sensor, kekeliruan khas pembaca adalah tertukar antara di sini hanya keandalan dan drift, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini hanya keandalan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini hanya keandalan dalam pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini hanya keandalan, drift, dan kalibrasi sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — di sini hanya keandalan; drift; dan kalibrasi sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini hanya keandalan, drift, dan kalibrasi sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor yang memuat di sini hanya keandalan: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada di sini hanya keandalan, drift, dan kalibrasi sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini hanya keandalan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: di sini hanya keandalan, drift, dan kalibrasi sensor untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme pemeliharaan dan penggantian langkah demi langkah; Batas keabsahan dan kegagalan model pemeliharaan dan penggantian; Pertanyaan terbuka terkait pemeliharaan dan penggantian; Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme pemeliharaan dan penggantian langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemeliharaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pemeliharaan dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian</li>
    <li>Pokok penggantian langkah demi langkah pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pemeliharaan dan penggantian meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pemeliharaan dan penggantian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian</li>
    <li>Pokok kegagalan model pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pemeliharaan dan penggantian langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pemeliharaan dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pemeliharaan dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pemeliharaan dan penggantian") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pemeliharaan dan penggantian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pemeliharaan dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian") dan subbab berikutnya ("Sintesis sementara mengenai pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemeliharaan dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang pemeliharaan dan penggantian". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada pemeliharaan dan penggantian dengan pakem servo berumpan-balik tertutup; stepper umumnya terbuka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Batas keabsahan uraian tentang pemeliharaan dan penggantian</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar pemeliharaan dan penggantian; Mekanisme pemeliharaan dan penggantian langkah demi langkah; Penerapan pemeliharaan dan penggantian pada kasus nyata; Batas keabsahan dan kegagalan model pemeliharaan dan penggantian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang pemeliharaan dan penggantian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian batas keabsahan uraian tentang pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang pemeliharaan dan penggantian</li>
    <li>Pokok hubungan dasar pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pemeliharaan dan penggantian meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang pemeliharaan dan penggantian. Ke depan, hasilnya diteruskan ke "Mekanisme pemeliharaan dan penggantian langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pemeliharaan dan penggantian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan-balik tertutup; stepper umumnya terbuka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pemeliharaan dan penggantian langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian batas keabsahan uraian tentang pemeliharaan dan penggantian. Pada akhir subbab, pembaca sanggup membedakan pemeliharaan dari penggantian dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang pemeliharaan dan penggantian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pemeliharaan dalam batas keabsahan uraian tentang pemeliharaan dan penggantian</li>
    <li>Pokok penggantian langkah demi langkah pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan-balik tertutup; stepper umumnya terbuka diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pemeliharaan dan penggantian") dan subbab berikutnya ("Penerapan pemeliharaan dan penggantian pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pemeliharaan dan penggantian pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pemeliharaan dan penggantian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (strain gauge: faktor gauge ±2 untuk foil logam); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan pemeliharaan dan penggantian pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian batas keabsahan uraian tentang pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pemeliharaan dalam batas keabsahan uraian tentang pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pemeliharaan dan penggantian langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pemeliharaan dan penggantian dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pemeliharaan dan penggantian, kekeliruan khas pembaca adalah tertukar antara pemeliharaan dan penggantian, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian batas keabsahan uraian tentang pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang pemeliharaan dan penggantian</li>
    <li>Pokok kegagalan model pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Penerapan pemeliharaan dan penggantian pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pemeliharaan dan penggantian pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian batas keabsahan uraian tentang pemeliharaan dan penggantian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemeliharaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pemeliharaan dalam batas keabsahan uraian tentang pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") dan subbab berikutnya ("Sintesis sementara mengenai pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pemeliharaan dan penggantian dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian batas keabsahan uraian tentang pemeliharaan dan penggantian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemeliharaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemeliharaan dalam batas keabsahan uraian tentang pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang pemeliharaan dan penggantian untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan pemeliharaan dan penggantian". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Contoh penerapan gagasan pemeliharaan dan penggantian</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar pemeliharaan dan penggantian; Bukti, data, dan contoh pendukung pemeliharaan dan penggantian; Penerapan pemeliharaan dan penggantian pada kasus nyata; Batas keabsahan dan kegagalan model pemeliharaan dan penggantian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan pemeliharaan dan penggantian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian contoh penerapan gagasan pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan pemeliharaan dan penggantian</li>
    <li>Pokok hubungan dasar pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pemeliharaan dan penggantian meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan pemeliharaan dan penggantian. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan pemeliharaan dan penggantian dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pemeliharaan dan penggantian, kekeliruan khas pembaca adalah tertukar antara pemeliharaan dan penggantian, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian contoh penerapan gagasan pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan pemeliharaan dan penggantian</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pemeliharaan pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pemeliharaan dan penggantian") dan subbab berikutnya ("Penerapan pemeliharaan dan penggantian pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pemeliharaan dan penggantian pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan pemeliharaan dan penggantian pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian contoh penerapan gagasan pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pemeliharaan dalam contoh penerapan gagasan pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada kasus nyata pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pemeliharaan dan penggantian") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pemeliharaan dan penggantian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan pemeliharaan dan penggantian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian contoh penerapan gagasan pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan pemeliharaan dan penggantian</li>
    <li>Pokok kegagalan model pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan pemeliharaan dan penggantian pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pemeliharaan dan penggantian pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan pemeliharaan dan penggantian dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian contoh penerapan gagasan pemeliharaan dan penggantian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemeliharaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pemeliharaan dalam contoh penerapan gagasan pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") dan subbab berikutnya ("Sintesis sementara mengenai pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian contoh penerapan gagasan pemeliharaan dan penggantian. Pada akhir subbab, pembaca sanggup membedakan pemeliharaan dari penggantian dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan pemeliharaan dan penggantian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemeliharaan dalam contoh penerapan gagasan pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — aktuator mengubah sinyal kendali menjadi gerak mekanik. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan pemeliharaan dan penggantian untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan pemeliharaan dan penggantian dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme audit instrumentasi. Klasifikasi SIL (safety integrity level) langkah demi langkah; Bukti, data, dan contoh pendukung audit instrumentasi. Klasifikasi SIL (safety integrity level); Salah tafsir yang lazim mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level); Pertanyaan terbuka terkait audit instrumentasi. Klasifikasi SIL (safety integrity level). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme audit instrumentasi. Klasifikasi SIL (safety integrity level) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan audit instrumentasi. Klasifikasi SIL (safety integrity level) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme audit instrumentasi. Klasifikasi SIL (safety integrity level) langkah demi langkah dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah audit instrumentasi. Klasifikasi SIL (safety integrity level), dibaca persis dalam pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (audit instrumentasi. Klasifikasi SIL (safety integrity level)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks audit instrumentasi. Klasifikasi SIL (safety integrity level).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) yang memuat audit instrumentasi. Klasifikasi SIL (safety integrity level): diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada audit instrumentasi. Klasifikasi SIL (safety integrity level) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada audit instrumentasi. Klasifikasi SIL (safety integrity level) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung audit instrumentasi. Klasifikasi SIL (safety integrity level)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, audit instrumentasi. Klasifikasi SIL (safety integrity level) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung audit instrumentasi. Klasifikasi SIL (safety integrity level)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada audit instrumentasi. Klasifikasi SIL (safety integrity level) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung audit instrumentasi. Klasifikasi SIL (safety integrity level)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan audit instrumentasi. Klasifikasi SIL (safety integrity level) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Pada akhir subbab, pembaca sanggup membedakan audit instrumentasi. Klasifikasi SIL (safety integrity level) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung audit instrumentasi. Klasifikasi SIL (safety integrity level) pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah audit instrumentasi. Klasifikasi SIL (safety integrity level), dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — audit instrumentasi. Klasifikasi SIL (safety integrity level) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks audit instrumentasi. Klasifikasi SIL (safety integrity level).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) yang memuat audit instrumentasi. Klasifikasi SIL (safety integrity level): diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada audit instrumentasi. Klasifikasi SIL (safety integrity level) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada audit instrumentasi. Klasifikasi SIL (safety integrity level) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Ruang subbab sebelumnya ("Mekanisme audit instrumentasi. Klasifikasi SIL (safety integrity level) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme audit instrumentasi. Klasifikasi SIL (safety integrity level) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, audit instrumentasi. Klasifikasi SIL (safety integrity level) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan audit instrumentasi. Klasifikasi SIL (safety integrity level) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok audit instrumentasi. Klasifikasi SIL (safety integrity level) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level) dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah audit instrumentasi. Klasifikasi SIL (safety integrity level), dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — audit instrumentasi. Klasifikasi SIL (safety integrity level) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks audit instrumentasi. Klasifikasi SIL (safety integrity level).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) yang memuat audit instrumentasi. Klasifikasi SIL (safety integrity level): diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada audit instrumentasi. Klasifikasi SIL (safety integrity level) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada audit instrumentasi. Klasifikasi SIL (safety integrity level) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung audit instrumentasi. Klasifikasi SIL (safety integrity level)") dan subbab berikutnya ("Pertanyaan terbuka terkait audit instrumentasi. Klasifikasi SIL (safety integrity level)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung audit instrumentasi. Klasifikasi SIL (safety integrity level)" sebagai bekal masuk; tanpa bekal itu, audit instrumentasi. Klasifikasi SIL (safety integrity level) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait audit instrumentasi. Klasifikasi SIL (safety integrity level)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada audit instrumentasi. Klasifikasi SIL (safety integrity level) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder inkremental menghitung pulsa; absolut membaca kode posisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait audit instrumentasi. Klasifikasi SIL (safety integrity level)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan audit instrumentasi. Klasifikasi SIL (safety integrity level) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait audit instrumentasi. Klasifikasi SIL (safety integrity level) dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah audit instrumentasi. Klasifikasi SIL (safety integrity level), dibaca persis dalam pakem kelompok Sensor dan Aktuator: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Unsur istilah yang menyusunnya (audit instrumentasi. Klasifikasi SIL (safety integrity level)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks audit instrumentasi. Klasifikasi SIL (safety integrity level).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) yang memuat audit instrumentasi. Klasifikasi SIL (safety integrity level): diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada audit instrumentasi. Klasifikasi SIL (safety integrity level) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada audit instrumentasi. Klasifikasi SIL (safety integrity level) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai audit instrumentasi. Klasifikasi SIL (safety integrity level)" sebagai bekal masuk; tanpa bekal itu, audit instrumentasi. Klasifikasi SIL (safety integrity level) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan audit instrumentasi. Klasifikasi SIL (safety integrity level) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok audit instrumentasi. Klasifikasi SIL (safety integrity level) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level)</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah audit instrumentasi. Klasifikasi SIL (safety integrity level), dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (audit instrumentasi. Klasifikasi SIL (safety integrity level)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks audit instrumentasi. Klasifikasi SIL (safety integrity level).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) yang memuat audit instrumentasi. Klasifikasi SIL (safety integrity level): diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada audit instrumentasi. Klasifikasi SIL (safety integrity level) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada audit instrumentasi. Klasifikasi SIL (safety integrity level) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada audit instrumentasi. Klasifikasi SIL (safety integrity level), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait audit instrumentasi. Klasifikasi SIL (safety integrity level)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait audit instrumentasi. Klasifikasi SIL (safety integrity level)" sebagai bekal masuk; tanpa bekal itu, audit instrumentasi. Klasifikasi SIL (safety integrity level) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang audit instrumentasi. Klasifikasi SIL (safety integrity level) untuk dipakai pada bab berikutnya, "Di sini hanya keandalan, drift, dan kalibrasi sensor". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Di sini hanya keandalan, drift, dan kalibrasi sensor</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor; Penerapan di sini hanya keandalan, drift, dan kalibrasi sensor pada kasus nyata; Batas keabsahan dan kegagalan model di sini hanya keandalan, drift, dan kalibrasi sensor; Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan di sini hanya keandalan, drift, dan kalibrasi sensor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian di sini hanya keandalan, drift, dan kalibrasi sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini hanya keandalan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok hubungan dasar di sini hanya keandalan pada subbab ini</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini hanya keandalan, drift, dan kalibrasi sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Pembaca dikenalkan pada kosakata pokoknya — di sini hanya keandalan; drift; dan kalibrasi sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di di sini hanya keandalan, drift, dan kalibrasi sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini hanya keandalan, drift, dan kalibrasi sensor diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini hanya keandalan, drift, dan kalibrasi sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini hanya keandalan dari awal sampai akhir: rumusan soal, penerapan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik pada di sini hanya keandalan, drift, dan kalibrasi sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini hanya keandalan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini hanya keandalan, drift, dan kalibrasi sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab berikutnya ("Penerapan di sini hanya keandalan, drift, dan kalibrasi sensor pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini hanya keandalan, drift, dan kalibrasi sensor meletakkan bekal bagi seluruh rangkaian di sini hanya keandalan, drift, dan kalibrasi sensor. Ke depan, hasilnya diteruskan ke "Penerapan di sini hanya keandalan, drift, dan kalibrasi sensor pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini hanya keandalan, drift, dan kalibrasi sensor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada di sini hanya keandalan, drift, dan kalibrasi sensor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan di sini hanya keandalan, drift, dan kalibrasi sensor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian di sini hanya keandalan, drift, dan kalibrasi sensor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini hanya keandalan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan di sini hanya keandalan dalam di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada kasus nyata pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini hanya keandalan, drift, dan kalibrasi sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — di sini hanya keandalan; drift; dan kalibrasi sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini hanya keandalan, drift, dan kalibrasi sensor bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini hanya keandalan, drift, dan kalibrasi sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi di sini hanya keandalan, drift, dan kalibrasi sensor diambil kasus yang memuat di sini hanya keandalan, lalu di sini hanya keandalan, drift, dan kalibrasi sensor dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini hanya keandalan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini hanya keandalan, drift, dan kalibrasi sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor") dan subbab berikutnya ("Batas keabsahan dan kegagalan model di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan di sini hanya keandalan, drift, dan kalibrasi sensor dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini hanya keandalan, drift, dan kalibrasi sensor, kekeliruan khas pembaca adalah tertukar antara di sini hanya keandalan dan drift, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian di sini hanya keandalan, drift, dan kalibrasi sensor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini hanya keandalan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok kegagalan model di sini hanya keandalan pada subbab ini</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini hanya keandalan, drift, dan kalibrasi sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — di sini hanya keandalan; drift; dan kalibrasi sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini hanya keandalan, drift, dan kalibrasi sensor diringkas oleh pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini hanya keandalan, drift, dan kalibrasi sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini hanya keandalan dari awal sampai akhir: rumusan soal, penerapan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi pada di sini hanya keandalan, drift, dan kalibrasi sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini hanya keandalan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini hanya keandalan, drift, dan kalibrasi sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini di sini hanya keandalan, drift, dan kalibrasi sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan di sini hanya keandalan, drift, dan kalibrasi sensor pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan di sini hanya keandalan, drift, dan kalibrasi sensor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini hanya keandalan, drift, dan kalibrasi sensor sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian di sini hanya keandalan, drift, dan kalibrasi sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini hanya keandalan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini hanya keandalan dalam di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini hanya keandalan, drift, dan kalibrasi sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Istilah penyusunnya — di sini hanya keandalan; drift; dan kalibrasi sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini hanya keandalan, drift, dan kalibrasi sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang di sini hanya keandalan, drift, dan kalibrasi sensor yang memuat di sini hanya keandalan: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada di sini hanya keandalan, drift, dan kalibrasi sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini hanya keandalan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model di sini hanya keandalan, drift, dan kalibrasi sensor") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini hanya keandalan, drift, dan kalibrasi sensor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan-balik tertutup; stepper umumnya terbuka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian di sini hanya keandalan, drift, dan kalibrasi sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini hanya keandalan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini hanya keandalan dalam di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini hanya keandalan, drift, dan kalibrasi sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — di sini hanya keandalan; drift; dan kalibrasi sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini hanya keandalan, drift, dan kalibrasi sensor bertumpu pada pakem kelompok ini: servo berumpan-balik tertutup; stepper umumnya terbuka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini hanya keandalan, drift, dan kalibrasi sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi di sini hanya keandalan, drift, dan kalibrasi sensor diambil kasus yang memuat di sini hanya keandalan, lalu di sini hanya keandalan, drift, dan kalibrasi sensor dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini hanya keandalan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini hanya keandalan, drift, dan kalibrasi sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal di sini hanya keandalan, drift, dan kalibrasi sensor untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan di sini hanya keandalan, drift, dan kalibrasi sensor dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi; Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi; Salah tafsir yang lazim mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi; Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Pada akhir subbab, pembaca sanggup membedakan kalibrasi: zero/span trimming dari 5-titik kalibrasi dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kalibrasi: zero/span trimming pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kalibrasi: zero/span trimming, 5-titik kalibrasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Unsur istilah yang menyusunnya (kalibrasi: zero/span trimming; 5-titik kalibrasi) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kalibrasi: zero/span trimming, 5-titik kalibrasi diringkas oleh pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kalibrasi: zero/span trimming, 5-titik kalibrasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kalibrasi: zero/span trimming dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada kalibrasi: zero/span trimming, 5-titik kalibrasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kalibrasi: zero/span trimming yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kalibrasi: zero/span trimming, 5-titik kalibrasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kalibrasi: zero/span trimming, 5-titik kalibrasi meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem servo berumpan-balik tertutup; stepper umumnya terbuka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kalibrasi: zero/span trimming dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok kegagalan model kalibrasi: zero/span trimming pada subbab ini</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kalibrasi: zero/span trimming, 5-titik kalibrasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kalibrasi: zero/span trimming, 5-titik kalibrasi diringkas oleh pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kalibrasi: zero/span trimming, 5-titik kalibrasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kalibrasi: zero/span trimming dari awal sampai akhir: rumusan soal, penerapan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi pada kalibrasi: zero/span trimming, 5-titik kalibrasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kalibrasi: zero/span trimming yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kalibrasi: zero/span trimming, 5-titik kalibrasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kalibrasi: zero/span trimming tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kalibrasi: zero/span trimming dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kalibrasi: zero/span trimming, 5-titik kalibrasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (karakteristik statis: linearitas, histeresis, resolusi, sensitivitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kalibrasi: zero/span trimming dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kalibrasi: zero/span trimming dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kalibrasi: zero/span trimming, 5-titik kalibrasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kalibrasi: zero/span trimming, 5-titik kalibrasi diringkas oleh pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kalibrasi: zero/span trimming, 5-titik kalibrasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kalibrasi: zero/span trimming dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada kalibrasi: zero/span trimming, 5-titik kalibrasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kalibrasi: zero/span trimming yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kalibrasi: zero/span trimming, 5-titik kalibrasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kalibrasi: zero/span trimming dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kalibrasi: zero/span trimming, 5-titik kalibrasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kalibrasi: zero/span trimming, 5-titik kalibrasi bertumpu pada pakem kelompok ini: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kalibrasi: zero/span trimming, 5-titik kalibrasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi diambil kasus yang memuat kalibrasi: zero/span trimming, lalu kalibrasi: zero/span trimming, 5-titik kalibrasi dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kalibrasi: zero/span trimming dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kalibrasi: zero/span trimming, 5-titik kalibrasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kalibrasi: zero/span trimming, 5-titik kalibrasi, kekeliruan khas pembaca adalah tertukar antara kalibrasi: zero/span trimming dan 5-titik kalibrasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kalibrasi: zero/span trimming — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — kalibrasi: zero/span trimming; 5-titik kalibrasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Sintesis sementara mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kalibrasi: zero/span trimming — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kalibrasi: zero/span trimming dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kalibrasi: zero/span trimming, 5-titik kalibrasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Istilah penyusunnya — kalibrasi: zero/span trimming; 5-titik kalibrasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kalibrasi: zero/span trimming, 5-titik kalibrasi bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kalibrasi: zero/span trimming, 5-titik kalibrasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi diambil kasus yang memuat kalibrasi: zero/span trimming, lalu kalibrasi: zero/span trimming, 5-titik kalibrasi dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kalibrasi: zero/span trimming dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kalibrasi: zero/span trimming, 5-titik kalibrasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada kalibrasi: zero/span trimming, 5-titik kalibrasi dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian di sini hanya keandalan, drift, dan kalibrasi sensor dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor; Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah; Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian di sini hanya keandalan, drift, dan kalibrasi sensor dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Pada akhir subbab, pembaca sanggup membedakan di sini hanya keandalan dari drift dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian di sini hanya keandalan dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini hanya keandalan, drift, dan kalibrasi sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Istilah penyusunnya — di sini hanya keandalan; drift; dan kalibrasi sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini hanya keandalan, drift, dan kalibrasi sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor yang memuat di sini hanya keandalan: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada di sini hanya keandalan, drift, dan kalibrasi sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini hanya keandalan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini hanya keandalan, drift, dan kalibrasi sensor meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini hanya keandalan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok hubungan dasar di sini hanya keandalan pada subbab ini</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini hanya keandalan, drift, dan kalibrasi sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Pembaca dikenalkan pada kosakata pokoknya — di sini hanya keandalan; drift; dan kalibrasi sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini hanya keandalan, drift, dan kalibrasi sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor yang memuat di sini hanya keandalan: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada di sini hanya keandalan, drift, dan kalibrasi sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini hanya keandalan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Pengertian di sini hanya keandalan, drift, dan kalibrasi sensor dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian di sini hanya keandalan, drift, dan kalibrasi sensor dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini hanya keandalan, drift, dan kalibrasi sensor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (strain gauge: faktor gauge ±2 untuk foil logam); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini hanya keandalan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme di sini hanya keandalan dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini hanya keandalan, drift, dan kalibrasi sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (di sini hanya keandalan; drift; dan kalibrasi sensor) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini hanya keandalan, drift, dan kalibrasi sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor yang memuat di sini hanya keandalan: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada di sini hanya keandalan, drift, dan kalibrasi sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini hanya keandalan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini hanya keandalan, drift, dan kalibrasi sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini hanya keandalan, drift, dan kalibrasi sensor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini hanya keandalan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini hanya keandalan dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini hanya keandalan, drift, dan kalibrasi sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — di sini hanya keandalan; drift; dan kalibrasi sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini hanya keandalan, drift, dan kalibrasi sensor diringkas oleh pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini hanya keandalan, drift, dan kalibrasi sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini hanya keandalan dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan-balik tertutup; stepper umumnya terbuka pada di sini hanya keandalan, drift, dan kalibrasi sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini hanya keandalan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini hanya keandalan, drift, dan kalibrasi sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Ruang subbab sebelumnya ("Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah") dan subbab berikutnya ("Sintesis sementara mengenai di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme di sini hanya keandalan, drift, dan kalibrasi sensor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai di sini hanya keandalan, drift, dan kalibrasi sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini hanya keandalan, drift, dan kalibrasi sensor sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai di sini hanya keandalan, drift, dan kalibrasi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini hanya keandalan, drift, dan kalibrasi sensor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini hanya keandalan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini hanya keandalan dalam sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor</li>
    <li>Pokok drift pada subbab ini</li>
    <li>Pokok dan kalibrasi sensor pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini hanya keandalan, drift, dan kalibrasi sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — aktuator mengubah sinyal kendali menjadi gerak mekanik. Unsur istilah yang menyusunnya (di sini hanya keandalan; drift; dan kalibrasi sensor) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini hanya keandalan, drift, dan kalibrasi sensor bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini hanya keandalan, drift, dan kalibrasi sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor diambil kasus yang memuat di sini hanya keandalan, lalu di sini hanya keandalan, drift, dan kalibrasi sensor dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini hanya keandalan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini hanya keandalan, drift, dan kalibrasi sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait di sini hanya keandalan, drift, dan kalibrasi sensor" sebagai bekal masuk; tanpa bekal itu, di sini hanya keandalan, drift, dan kalibrasi sensor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor untuk dipakai pada bab berikutnya, "Keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang di sini hanya keandalan, drift, dan kalibrasi sensor dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar loop check dan dokumentasi; Mekanisme loop check dan dokumentasi langkah demi langkah; Pertanyaan terbuka terkait loop check dan dokumentasi; Sejarah singkat pemahaman tentang loop check dan dokumentasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan loop check dari dokumentasi dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar loop check pada subbab ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — loop check; dokumentasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme loop check dan dokumentasi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop check dan dokumentasi meletakkan bekal bagi seluruh rangkaian keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme loop check dan dokumentasi langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop check dan dokumentasi, kekeliruan khas pembaca adalah tertukar antara loop check dan dokumentasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme loop check dan dokumentasi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan loop check dari dokumentasi dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop check dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini</li>
    <li>Pokok dokumentasi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop check dan dokumentasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop check dan dokumentasi diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop check dan dokumentasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop check dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan-balik tertutup; stepper umumnya terbuka pada loop check dan dokumentasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop check yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop check dan dokumentasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop check dan dokumentasi") dan subbab berikutnya ("Pertanyaan terbuka terkait loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop check dan dokumentasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loop check dan dokumentasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop check — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait loop check dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop check dan dokumentasi sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (loop check; dokumentasi) diurai lebih dulu, sebab kekeliruan pada keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop check dan dokumentasi diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop check dan dokumentasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop check dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada loop check dan dokumentasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop check yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop check dan dokumentasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme loop check dan dokumentasi langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme loop check dan dokumentasi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop check dan dokumentasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan loop check dari dokumentasi dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop check dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop check dan dokumentasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — loop check; dokumentasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop check dan dokumentasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop check dan dokumentasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini yang memuat loop check: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan-balik tertutup; stepper umumnya terbuka diterapkan pada loop check dan dokumentasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop check diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop check dan dokumentasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait loop check dan dokumentasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop check tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan loop check dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop check dan dokumentasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Pembaca dikenalkan pada kosakata pokoknya — loop check; dokumentasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop check dan dokumentasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop check dan dokumentasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini yang memuat loop check: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada loop check dan dokumentasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop check diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop check dan dokumentasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop check dan dokumentasi") dan subbab berikutnya ("Sintesis sementara mengenai loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai loop check dan dokumentasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loop check dan dokumentasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (karakteristik statis: linearitas, histeresis, resolusi, sensitivitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai loop check dan dokumentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop check dan dokumentasi secara tepat dalam rangkaian keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop check tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai loop check dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini</li>
    <li>Pokok dokumentasi pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop check dan dokumentasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — encoder inkremental menghitung pulsa; absolut membaca kode posisi. Unsur istilah yang menyusunnya (loop check; dokumentasi) diurai lebih dulu, sebab kekeliruan pada keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop check dan dokumentasi bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop check dan dokumentasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini diambil kasus yang memuat loop check, lalu loop check dan dokumentasi dikerjakan mengikuti pakem servo berumpan-balik tertutup; stepper umumnya terbuka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop check dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop check dan dokumentasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan loop check dan dokumentasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan loop check dan dokumentasi" sebagai bekal masuk; tanpa bekal itu, loop check dan dokumentasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan loop check dan dokumentasi dengan bahasan lain di buku ini dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian interval kalibrasi dan penelusuran (traceability) standar dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar; Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata; Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian interval kalibrasi dan penelusuran (traceability) standar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok interval kalibrasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian interval kalibrasi dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok penelusuran (traceability) standar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: interval kalibrasi dan penelusuran (traceability) standar dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — interval kalibrasi; penelusuran (traceability) standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada interval kalibrasi dan penelusuran (traceability) standar bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal interval kalibrasi dan penelusuran (traceability) standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar diambil kasus yang memuat interval kalibrasi, lalu interval kalibrasi dan penelusuran (traceability) standar dikerjakan mengikuti pakem strain gauge: faktor gauge ±2 untuk foil logam sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data interval kalibrasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga interval kalibrasi dan penelusuran (traceability) standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, interval kalibrasi dan penelusuran (traceability) standar meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Pada akhir subbab, pembaca sanggup membedakan interval kalibrasi dari penelusuran (traceability) standar dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok hubungan dasar interval kalibrasi pada subbab ini</li>
    <li>Pokok penelusuran (traceability) standar pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah interval kalibrasi dan penelusuran (traceability) standar, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (interval kalibrasi; penelusuran (traceability) standar) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks interval kalibrasi dan penelusuran (traceability) standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada interval kalibrasi dan penelusuran (traceability) standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar yang memuat interval kalibrasi: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada interval kalibrasi dan penelusuran (traceability) standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada interval kalibrasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada interval kalibrasi dan penelusuran (traceability) standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Pengertian interval kalibrasi dan penelusuran (traceability) standar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian interval kalibrasi dan penelusuran (traceability) standar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada interval kalibrasi dan penelusuran (traceability) standar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (aktuator mengubah sinyal kendali menjadi gerak mekanik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok interval kalibrasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan interval kalibrasi dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok penelusuran (traceability) standar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti interval kalibrasi dan penelusuran (traceability) standar sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — interval kalibrasi; penelusuran (traceability) standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur interval kalibrasi dan penelusuran (traceability) standar diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi interval kalibrasi dan penelusuran (traceability) standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus interval kalibrasi dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada interval kalibrasi dan penelusuran (traceability) standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data interval kalibrasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang interval kalibrasi dan penelusuran (traceability) standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar") dan subbab berikutnya ("Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil interval kalibrasi dan penelusuran (traceability) standar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada interval kalibrasi dan penelusuran (traceability) standar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan-balik tertutup; stepper umumnya terbuka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok interval kalibrasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait interval kalibrasi dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok penelusuran (traceability) standar pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: interval kalibrasi dan penelusuran (traceability) standar dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — interval kalibrasi; penelusuran (traceability) standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada interval kalibrasi dan penelusuran (traceability) standar bertumpu pada pakem kelompok ini: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal interval kalibrasi dan penelusuran (traceability) standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar diambil kasus yang memuat interval kalibrasi, lalu interval kalibrasi dan penelusuran (traceability) standar dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data interval kalibrasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga interval kalibrasi dan penelusuran (traceability) standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam interval kalibrasi dan penelusuran (traceability) standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar dengan pakem servo berumpan-balik tertutup; stepper umumnya terbuka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam interval kalibrasi dan penelusuran (traceability) standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil interval kalibrasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam interval kalibrasi dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok penelusuran (traceability) standar pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti interval kalibrasi dan penelusuran (traceability) standar sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (interval kalibrasi; penelusuran (traceability) standar) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur interval kalibrasi dan penelusuran (traceability) standar diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi interval kalibrasi dan penelusuran (traceability) standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus interval kalibrasi dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada interval kalibrasi dan penelusuran (traceability) standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data interval kalibrasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang interval kalibrasi dan penelusuran (traceability) standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada interval kalibrasi dan penelusuran (traceability) standar untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil interval kalibrasi dan penelusuran (traceability) standar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kalibrasi: zero/span trimming, 5-titik kalibrasi; Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi; Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kalibrasi: zero/span trimming dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kalibrasi: zero/span trimming dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kalibrasi: zero/span trimming, 5-titik kalibrasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (kalibrasi: zero/span trimming; 5-titik kalibrasi) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kalibrasi: zero/span trimming, 5-titik kalibrasi bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kalibrasi: zero/span trimming, 5-titik kalibrasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi diambil kasus yang memuat kalibrasi: zero/span trimming, lalu kalibrasi: zero/span trimming, 5-titik kalibrasi dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kalibrasi: zero/span trimming dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kalibrasi: zero/span trimming, 5-titik kalibrasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kalibrasi: zero/span trimming, 5-titik kalibrasi meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi dengan pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kalibrasi: zero/span trimming dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok hubungan dasar kalibrasi: zero/span trimming pada subbab ini</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kalibrasi: zero/span trimming, 5-titik kalibrasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — kalibrasi: zero/span trimming; 5-titik kalibrasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kalibrasi: zero/span trimming, 5-titik kalibrasi bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kalibrasi: zero/span trimming, 5-titik kalibrasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi diambil kasus yang memuat kalibrasi: zero/span trimming, lalu kalibrasi: zero/span trimming, 5-titik kalibrasi dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kalibrasi: zero/span trimming dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kalibrasi: zero/span trimming, 5-titik kalibrasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kalibrasi: zero/span trimming, 5-titik kalibrasi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi dengan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kalibrasi: zero/span trimming, 5-titik kalibrasi, kekeliruan khas pembaca adalah tertukar antara kalibrasi: zero/span trimming dan 5-titik kalibrasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kalibrasi: zero/span trimming tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kalibrasi: zero/span trimming pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kalibrasi: zero/span trimming, 5-titik kalibrasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (kalibrasi: zero/span trimming; 5-titik kalibrasi) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kalibrasi: zero/span trimming, 5-titik kalibrasi bertumpu pada pakem kelompok ini: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kalibrasi: zero/span trimming, 5-titik kalibrasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi diambil kasus yang memuat kalibrasi: zero/span trimming, lalu kalibrasi: zero/span trimming, 5-titik kalibrasi dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kalibrasi: zero/span trimming dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kalibrasi: zero/span trimming, 5-titik kalibrasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Pada akhir subbab, pembaca sanggup membedakan kalibrasi: zero/span trimming dari 5-titik kalibrasi dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kalibrasi: zero/span trimming dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kalibrasi: zero/span trimming — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kalibrasi: zero/span trimming, 5-titik kalibrasi dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kalibrasi: zero/span trimming, 5-titik kalibrasi bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kalibrasi: zero/span trimming, 5-titik kalibrasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi diambil kasus yang memuat kalibrasi: zero/span trimming, lalu kalibrasi: zero/span trimming, 5-titik kalibrasi dikerjakan mengikuti pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kalibrasi: zero/span trimming dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kalibrasi: zero/span trimming, 5-titik kalibrasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi dengan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kalibrasi: zero/span trimming, 5-titik kalibrasi, kekeliruan khas pembaca adalah tertukar antara kalibrasi: zero/span trimming dan 5-titik kalibrasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kalibrasi: zero/span trimming dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi") dan subbab berikutnya ("Sintesis sementara mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem strain gauge: faktor gauge ±2 untuk foil logam dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kalibrasi: zero/span trimming, 5-titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kalibrasi: zero/span trimming, 5-titik kalibrasi secara tepat dalam rangkaian pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kalibrasi: zero/span trimming tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kalibrasi: zero/span trimming dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi</li>
    <li>Pokok 5-titik kalibrasi pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kalibrasi: zero/span trimming, 5-titik kalibrasi, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — kalibrasi: zero/span trimming; 5-titik kalibrasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kalibrasi: zero/span trimming, 5-titik kalibrasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi yang memuat kalibrasi: zero/span trimming: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada kalibrasi: zero/span trimming, 5-titik kalibrasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kalibrasi: zero/span trimming diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kalibrasi: zero/span trimming, 5-titik kalibrasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kalibrasi: zero/span trimming, 5-titik kalibrasi" sebagai bekal masuk; tanpa bekal itu, kalibrasi: zero/span trimming, 5-titik kalibrasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar kalibrasi: zero/span trimming, 5-titik kalibrasi untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang fail-safe design sensor". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Batas keabsahan uraian tentang fail-safe design sensor</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian fail-safe design sensor dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fail-safe design sensor; Mekanisme fail-safe design sensor langkah demi langkah; Penerapan fail-safe design sensor pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang fail-safe design sensor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fail-safe design sensor dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian batas keabsahan uraian tentang fail-safe design sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fail-safe design sensor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fail-safe design sensor dalam batas keabsahan uraian tentang fail-safe design sensor</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fail-safe design sensor dipahami mengikuti pakem kelompok Sensor dan Aktuator — RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (fail-safe design sensor) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fail-safe design sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fail-safe design sensor bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fail-safe design sensor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang fail-safe design sensor diambil kasus yang memuat fail-safe design sensor, lalu fail-safe design sensor dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fail-safe design sensor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fail-safe design sensor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fail-safe design sensor. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fail-safe design sensor meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang fail-safe design sensor. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar fail-safe design sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang fail-safe design sensor dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian batas keabsahan uraian tentang fail-safe design sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fail-safe design sensor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang fail-safe design sensor</li>
    <li>Pokok hubungan dasar fail-safe design sensor pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fail-safe design sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: strain gauge: faktor gauge ±2 untuk foil logam. Istilah penyusunnya — fail-safe design sensor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang fail-safe design sensor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fail-safe design sensor diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fail-safe design sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fail-safe design sensor dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada fail-safe design sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fail-safe design sensor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fail-safe design sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang fail-safe design sensor. Ruang subbab sebelumnya ("Pengertian fail-safe design sensor dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme fail-safe design sensor langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fail-safe design sensor dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme fail-safe design sensor langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fail-safe design sensor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fail-safe design sensor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang fail-safe design sensor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme fail-safe design sensor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian batas keabsahan uraian tentang fail-safe design sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fail-safe design sensor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fail-safe design sensor langkah demi langkah dalam batas keabsahan uraian tentang fail-safe design sensor</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fail-safe design sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Pembaca dikenalkan pada kosakata pokoknya — fail-safe design sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang fail-safe design sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fail-safe design sensor diringkas oleh pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fail-safe design sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fail-safe design sensor dari awal sampai akhir: rumusan soal, penerapan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar pada fail-safe design sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fail-safe design sensor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fail-safe design sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fail-safe design sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fail-safe design sensor") dan subbab berikutnya ("Penerapan fail-safe design sensor pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fail-safe design sensor" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fail-safe design sensor pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fail-safe design sensor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fail-safe design sensor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang fail-safe design sensor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan fail-safe design sensor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian batas keabsahan uraian tentang fail-safe design sensor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fail-safe design sensor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fail-safe design sensor pada kasus nyata dalam batas keabsahan uraian tentang fail-safe design sensor</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fail-safe design sensor sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (fail-safe design sensor) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fail-safe design sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fail-safe design sensor diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fail-safe design sensor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fail-safe design sensor dari awal sampai akhir: rumusan soal, penerapan pakem strain gauge: faktor gauge ±2 untuk foil logam pada fail-safe design sensor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fail-safe design sensor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fail-safe design sensor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fail-safe design sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fail-safe design sensor langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fail-safe design sensor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fail-safe design sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fail-safe design sensor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fail-safe design sensor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang fail-safe design sensor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian batas keabsahan uraian tentang fail-safe design sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fail-safe design sensor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fail-safe design sensor dalam batas keabsahan uraian tentang fail-safe design sensor</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fail-safe design sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (fail-safe design sensor) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fail-safe design sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fail-safe design sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fail-safe design sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fail-safe design sensor yang memuat fail-safe design sensor: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada fail-safe design sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fail-safe design sensor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fail-safe design sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fail-safe design sensor. Ruang subbab sebelumnya ("Penerapan fail-safe design sensor pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fail-safe design sensor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fail-safe design sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian batas keabsahan uraian tentang fail-safe design sensor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fail-safe design sensor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fail-safe design sensor dalam batas keabsahan uraian tentang fail-safe design sensor</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fail-safe design sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (fail-safe design sensor) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fail-safe design sensor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fail-safe design sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fail-safe design sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fail-safe design sensor yang memuat fail-safe design sensor: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada fail-safe design sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fail-safe design sensor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fail-safe design sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fail-safe design sensor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fail-safe design sensor") dan subbab berikutnya ("Sintesis sementara mengenai fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fail-safe design sensor" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fail-safe design sensor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem aktuator mengubah sinyal kendali menjadi gerak mekanik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai fail-safe design sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fail-safe design sensor secara tepat dalam rangkaian batas keabsahan uraian tentang fail-safe design sensor. Pada akhir subbab, pembaca sanggup membedakan fail-safe design sensor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang fail-safe design sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fail-safe design sensor dalam batas keabsahan uraian tentang fail-safe design sensor</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fail-safe design sensor, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — fail-safe design sensor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang fail-safe design sensor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fail-safe design sensor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fail-safe design sensor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fail-safe design sensor yang memuat fail-safe design sensor: diketahui dan ditanyakan ditulis lebih dulu, pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti diterapkan pada fail-safe design sensor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fail-safe design sensor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fail-safe design sensor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fail-safe design sensor. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fail-safe design sensor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam fail-safe design sensor" sebagai bekal masuk; tanpa bekal itu, fail-safe design sensor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang fail-safe design sensor untuk dipakai pada bab berikutnya, "Studi kasus: pemeliharaan dan penggantian pada sistem nyata". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: pemeliharaan dan penggantian pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pemeliharaan dan penggantian; Mekanisme pemeliharaan dan penggantian langkah demi langkah; Bukti, data, dan contoh pendukung pemeliharaan dan penggantian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: pemeliharaan dan penggantian pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian studi kasus: pemeliharaan dan penggantian pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan pemeliharaan dari penggantian dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pemeliharaan dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: pemeliharaan dan penggantian pada sistem nyata yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: pemeliharaan dan penggantian pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pemeliharaan dan penggantian meletakkan bekal bagi seluruh rangkaian studi kasus: pemeliharaan dan penggantian pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian studi kasus: pemeliharaan dan penggantian pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemeliharaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata</li>
    <li>Pokok hubungan dasar pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: pemeliharaan dan penggantian pada sistem nyata yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: pemeliharaan dan penggantian pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme pemeliharaan dan penggantian langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pemeliharaan dan penggantian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (aktuator mengubah sinyal kendali menjadi gerak mekanik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme pemeliharaan dan penggantian langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian studi kasus: pemeliharaan dan penggantian pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pemeliharaan dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata</li>
    <li>Pokok penggantian langkah demi langkah pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada studi kasus: pemeliharaan dan penggantian pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: pemeliharaan dan penggantian pada sistem nyata yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pemeliharaan dan penggantian") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pemeliharaan dan penggantian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian studi kasus: pemeliharaan dan penggantian pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan pemeliharaan dari penggantian dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pemeliharaan pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada studi kasus: pemeliharaan dan penggantian pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pemeliharaan dan penggantian langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian studi kasus: pemeliharaan dan penggantian pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pemeliharaan dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: pemeliharaan dan penggantian pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: pemeliharaan dan penggantian pada sistem nyata yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pemeliharaan dan penggantian") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian studi kasus: pemeliharaan dan penggantian pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pemeliharaan dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: aktuator mengubah sinyal kendali menjadi gerak mekanik. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: pemeliharaan dan penggantian pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: pemeliharaan dan penggantian pada sistem nyata yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: pemeliharaan dan penggantian pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: pemeliharaan dan penggantian pada sistem nyata untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar pemeliharaan dan penggantian". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pertanyaan terbuka seputar pemeliharaan dan penggantian</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini; Mekanisme pemeliharaan dan penggantian langkah demi langkah; Batas keabsahan dan kegagalan model pemeliharaan dan penggantian; Sejarah singkat pemahaman tentang pemeliharaan dan penggantian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar pemeliharaan dan penggantian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian pertanyaan terbuka seputar pemeliharaan dan penggantian. Pada akhir subbab, pembaca sanggup membedakan pemeliharaan dari penggantian dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar pemeliharaan dan penggantian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pemeliharaan dalam pertanyaan terbuka seputar pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pemeliharaan dan penggantian sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pemeliharaan dan penggantian diringkas oleh pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pemeliharaan dan penggantian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pemeliharaan dari awal sampai akhir: rumusan soal, penerapan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik pada pemeliharaan dan penggantian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pemeliharaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pemeliharaan dan penggantian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pemeliharaan dan penggantian meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar pemeliharaan dan penggantian. Ke depan, hasilnya diteruskan ke "Mekanisme pemeliharaan dan penggantian langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pemeliharaan dan penggantian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pemeliharaan dan penggantian langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian pertanyaan terbuka seputar pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pemeliharaan dalam pertanyaan terbuka seputar pemeliharaan dan penggantian</li>
    <li>Pokok penggantian langkah demi langkah pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pemeliharaan dan penggantian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar pemeliharaan dan penggantian dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pemeliharaan dan penggantian, kekeliruan khas pembaca adalah tertukar antara pemeliharaan dan penggantian, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian pertanyaan terbuka seputar pemeliharaan dan penggantian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pemeliharaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar pemeliharaan dan penggantian</li>
    <li>Pokok kegagalan model pemeliharaan pada subbab ini</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — pemeliharaan; penggantian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar pemeliharaan dan penggantian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Mekanisme pemeliharaan dan penggantian langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pemeliharaan dan penggantian langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian pertanyaan terbuka seputar pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pemeliharaan dalam pertanyaan terbuka seputar pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pemeliharaan dan penggantian dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (pemeliharaan; penggantian) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar pemeliharaan dan penggantian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pemeliharaan dan penggantian bertumpu pada pakem kelompok ini: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pemeliharaan dan penggantian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar pemeliharaan dan penggantian diambil kasus yang memuat pemeliharaan, lalu pemeliharaan dan penggantian dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pemeliharaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pemeliharaan dan penggantian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemeliharaan dan penggantian") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar pemeliharaan dan penggantian dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian pertanyaan terbuka seputar pemeliharaan dan penggantian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pemeliharaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pemeliharaan dalam pertanyaan terbuka seputar pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar pemeliharaan dan penggantian. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pemeliharaan dan penggantian") dan subbab berikutnya ("Sintesis sementara mengenai pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pemeliharaan dan penggantian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pemeliharaan dan penggantian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (karakteristik statis: linearitas, histeresis, resolusi, sensitivitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pemeliharaan dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pemeliharaan dan penggantian secara tepat dalam rangkaian pertanyaan terbuka seputar pemeliharaan dan penggantian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pemeliharaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemeliharaan dalam pertanyaan terbuka seputar pemeliharaan dan penggantian</li>
    <li>Pokok penggantian pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pemeliharaan dan penggantian, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — pemeliharaan; penggantian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar pemeliharaan dan penggantian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pemeliharaan dan penggantian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pemeliharaan dan penggantian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar pemeliharaan dan penggantian yang memuat pemeliharaan: diketahui dan ditanyakan ditulis lebih dulu, pakem strain gauge: faktor gauge ±2 untuk foil logam diterapkan pada pemeliharaan dan penggantian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pemeliharaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pemeliharaan dan penggantian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar pemeliharaan dan penggantian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pemeliharaan dan penggantian" sebagai bekal masuk; tanpa bekal itu, pemeliharaan dan penggantian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar pemeliharaan dan penggantian untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar; Mekanisme interval kalibrasi dan penelusuran (traceability) standar langkah demi langkah; Bukti, data, dan contoh pendukung interval kalibrasi dan penelusuran (traceability) standar; Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil interval kalibrasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok hubungan dasar interval kalibrasi pada subbab ini</li>
    <li>Pokok penelusuran (traceability) standar pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: interval kalibrasi dan penelusuran (traceability) standar dipahami mengikuti pakem kelompok Sensor dan Aktuator — sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — interval kalibrasi; penelusuran (traceability) standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada interval kalibrasi dan penelusuran (traceability) standar bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal interval kalibrasi dan penelusuran (traceability) standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar diambil kasus yang memuat interval kalibrasi, lalu interval kalibrasi dan penelusuran (traceability) standar dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data interval kalibrasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga interval kalibrasi dan penelusuran (traceability) standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab berikutnya ("Mekanisme interval kalibrasi dan penelusuran (traceability) standar langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, interval kalibrasi dan penelusuran (traceability) standar meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Ke depan, hasilnya diteruskan ke "Mekanisme interval kalibrasi dan penelusuran (traceability) standar langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada interval kalibrasi dan penelusuran (traceability) standar, kekeliruan khas pembaca adalah tertukar antara interval kalibrasi dan penelusuran (traceability) standar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme interval kalibrasi dan penelusuran (traceability) standar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai interval kalibrasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme interval kalibrasi dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok penelusuran (traceability) standar langkah demi langkah pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti interval kalibrasi dan penelusuran (traceability) standar sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — interval kalibrasi; penelusuran (traceability) standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur interval kalibrasi dan penelusuran (traceability) standar diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi interval kalibrasi dan penelusuran (traceability) standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus interval kalibrasi dari awal sampai akhir: rumusan soal, penerapan pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti pada interval kalibrasi dan penelusuran (traceability) standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data interval kalibrasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang interval kalibrasi dan penelusuran (traceability) standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar") dan subbab berikutnya ("Bukti, data, dan contoh pendukung interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar interval kalibrasi dan penelusuran (traceability) standar" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung interval kalibrasi dan penelusuran (traceability) standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil interval kalibrasi dan penelusuran (traceability) standar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada interval kalibrasi dan penelusuran (traceability) standar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung interval kalibrasi dan penelusuran (traceability) standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil interval kalibrasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung interval kalibrasi pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah interval kalibrasi dan penelusuran (traceability) standar, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — interval kalibrasi; penelusuran (traceability) standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks interval kalibrasi dan penelusuran (traceability) standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada interval kalibrasi dan penelusuran (traceability) standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar yang memuat interval kalibrasi: diketahui dan ditanyakan ditulis lebih dulu, pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar diterapkan pada interval kalibrasi dan penelusuran (traceability) standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada interval kalibrasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada interval kalibrasi dan penelusuran (traceability) standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Mekanisme interval kalibrasi dan penelusuran (traceability) standar langkah demi langkah") dan subbab berikutnya ("Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme interval kalibrasi dan penelusuran (traceability) standar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem servo berumpan-balik tertutup; stepper umumnya terbuka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok interval kalibrasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan interval kalibrasi dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok penelusuran (traceability) standar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti interval kalibrasi dan penelusuran (traceability) standar sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Unsur istilah yang menyusunnya (interval kalibrasi; penelusuran (traceability) standar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur interval kalibrasi dan penelusuran (traceability) standar diringkas oleh pakem kelompok berikut: aktuator mengubah sinyal kendali menjadi gerak mekanik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi interval kalibrasi dan penelusuran (traceability) standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus interval kalibrasi dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada interval kalibrasi dan penelusuran (traceability) standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data interval kalibrasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang interval kalibrasi dan penelusuran (traceability) standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung interval kalibrasi dan penelusuran (traceability) standar") dan subbab berikutnya ("Batas keabsahan dan kegagalan model interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung interval kalibrasi dan penelusuran (traceability) standar" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model interval kalibrasi dan penelusuran (traceability) standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil interval kalibrasi dan penelusuran (traceability) standar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada interval kalibrasi dan penelusuran (traceability) standar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model interval kalibrasi dan penelusuran (traceability) standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Pada akhir subbab, pembaca sanggup membedakan interval kalibrasi dari penelusuran (traceability) standar dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok kegagalan model interval kalibrasi pada subbab ini</li>
    <li>Pokok penelusuran (traceability) standar pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah interval kalibrasi dan penelusuran (traceability) standar, dibaca persis dalam pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Istilah penyusunnya — interval kalibrasi; penelusuran (traceability) standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: strain gauge: faktor gauge ±2 untuk foil logam. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks interval kalibrasi dan penelusuran (traceability) standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada interval kalibrasi dan penelusuran (traceability) standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar yang memuat interval kalibrasi: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan-balik tertutup; stepper umumnya terbuka diterapkan pada interval kalibrasi dan penelusuran (traceability) standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada interval kalibrasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada interval kalibrasi dan penelusuran (traceability) standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan interval kalibrasi dan penelusuran (traceability) standar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait interval kalibrasi dan penelusuran (traceability) standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan interval kalibrasi dan penelusuran (traceability) standar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Pada akhir subbab, pembaca sanggup membedakan interval kalibrasi dari penelusuran (traceability) standar dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait interval kalibrasi dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar</li>
    <li>Pokok penelusuran (traceability) standar pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti interval kalibrasi dan penelusuran (traceability) standar sebagaimana dirumuskan pakem kelompok Sensor dan Aktuator: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Pembaca dikenalkan pada kosakata pokoknya — interval kalibrasi; penelusuran (traceability) standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur interval kalibrasi dan penelusuran (traceability) standar diringkas oleh pakem kelompok berikut: servo berumpan-balik tertutup; stepper umumnya terbuka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi interval kalibrasi dan penelusuran (traceability) standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus interval kalibrasi dari awal sampai akhir: rumusan soal, penerapan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas pada interval kalibrasi dan penelusuran (traceability) standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data interval kalibrasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang interval kalibrasi dan penelusuran (traceability) standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model interval kalibrasi dan penelusuran (traceability) standar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model interval kalibrasi dan penelusuran (traceability) standar" sebagai bekal masuk; tanpa bekal itu, interval kalibrasi dan penelusuran (traceability) standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang interval kalibrasi dan penelusuran (traceability) standar untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem strain gauge: faktor gauge ±2 untuk foil logam; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil interval kalibrasi dan penelusuran (traceability) standar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem encoder inkremental menghitung pulsa; absolut membaca kode posisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem aktuator mengubah sinyal kendali menjadi gerak mekanik diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem aktuator mengubah sinyal kendali menjadi gerak mekanik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: aktuator mengubah sinyal kendali menjadi gerak mekanik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dengan pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Sensor dan Aktuator: servo berumpan-balik tertutup; stepper umumnya terbuka. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder inkremental menghitung pulsa; absolut membaca kode posisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dengan pakem karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sensor dan Aktuator — servo berumpan-balik tertutup; stepper umumnya terbuka. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: strain gauge: faktor gauge ±2 untuk foil logam. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Sensor dan Aktuator. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability dengan pakem aktuator mengubah sinyal kendali menjadi gerak mekanik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
