<h1>Pengujian: Unit, Integration, dan E2E</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Pengujian (unit, integration, e2e; piramida testing; tools: Jest, Pytest, Cypress, Playwright; aplikasi: kualitas perangkat lunak); aplikasi di industri. TIDAK membahas TDD (dibahas di Buku 25)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E dengan pakem Postman dan REST Assured mengotomasi uji API; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem cakupan kode bukan kualitas assertion; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem mock dan stub mengisolasi unit yang diuji, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem cakupan kode bukan kualitas assertion; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi di industri". Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: pengujian: Unit, Integration, dan E2E dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bukti dan data mengenai aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di industri; Penerapan aplikasi di industri pada kasus nyata; Pertanyaan terbuka terkait aplikasi di industri; Sejarah singkat pemahaman tentang aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: cakupan kode bukan kualitas assertion. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem TDD berirama merah-hijau-refaktor sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi di industri. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di industri dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem Postman dan REST Assured mengotomasi uji API pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi di industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem TDD berirama merah-hijau-refaktor, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di industri dengan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem cakupan kode bukan kualitas assertion diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi di industri untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Postman dan REST Assured mengotomasi uji API); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright; Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah; Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright; Salah tafsir yang lazim mengenai tools: Jest, Pytest, Cypress, Playwright. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Pada akhir subbab, pembaca sanggup membedakan tools: Jest dari pytest dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok hubungan dasar tools: Jest pada subbab ini</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: cakupan kode bukan kualitas assertion. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Ruang subbab berikutnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tools: Jest, Pytest, Cypress, Playwright meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Ke depan, hasilnya diteruskan ke "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tools: Jest, Pytest, Cypress, Playwright rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem cakupan kode bukan kualitas assertion, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Pada akhir subbab, pembaca sanggup membedakan tools: Jest dari pytest dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tools: Jest dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: cakupan kode bukan kualitas assertion. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tools: Jest, Pytest, Cypress, Playwright ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (cakupan kode bukan kualitas assertion); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tools: Jest tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok kegagalan model tools: Jest pada subbab ini</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem TDD berirama merah-hijau-refaktor diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tools: Jest dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem Postman dan REST Assured mengotomasi uji API pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Sejarah singkat pemahaman tentang tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tools: Jest, Pytest, Cypress, Playwright rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem TDD berirama merah-hijau-refaktor, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tools: Jest — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang tools: Jest dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: Postman dan REST Assured mengotomasi uji API. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem TDD berirama merah-hijau-refaktor pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Sintesis sementara mengenai tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem cakupan kode bukan kualitas assertion; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Pada akhir subbab, pembaca sanggup membedakan tools: Jest dari pytest dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tools: Jest dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem Postman dan REST Assured mengotomasi uji API diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang tools: Jest, Pytest, Cypress, Playwright untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem mock dan stub mengisolasi unit yang diuji dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi: kualitas perangkat lunak) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak); Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: kualitas perangkat lunak) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: kualitas perangkat lunak) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: kualitas perangkat lunak) dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: kualitas perangkat lunak) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: kualitas perangkat lunak) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</li>
    <li>Pokok hubungan dasar aplikasi: kualitas perangkat lunak) pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Pengertian aplikasi: kualitas perangkat lunak) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: kualitas perangkat lunak) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) dengan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: kualitas perangkat lunak), kekeliruan khas pembaca adalah tertukar antara aplikasi: kualitas perangkat lunak) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: kualitas perangkat lunak) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: kualitas perangkat lunak) sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: kualitas perangkat lunak) diringkas oleh pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: kualitas perangkat lunak) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: kualitas perangkat lunak) dari awal sampai akhir: rumusan soal, penerapan pakem TDD berirama merah-hijau-refaktor pada aplikasi: kualitas perangkat lunak), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: kualitas perangkat lunak) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: kualitas perangkat lunak) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: kualitas perangkat lunak) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: kualitas perangkat lunak) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Postman dan REST Assured mengotomasi uji API, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: kualitas perangkat lunak) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak) dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: kualitas perangkat lunak) sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: kualitas perangkat lunak) diringkas oleh pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: kualitas perangkat lunak) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: kualitas perangkat lunak) dari awal sampai akhir: rumusan soal, penerapan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung pada aplikasi: kualitas perangkat lunak), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: kualitas perangkat lunak) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: kualitas perangkat lunak) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem TDD berirama merah-hijau-refaktor; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: kualitas perangkat lunak) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: kualitas perangkat lunak) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak) dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: kualitas perangkat lunak) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) dengan pakem Postman dan REST Assured mengotomasi uji API; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: kualitas perangkat lunak), kekeliruan khas pembaca adalah tertukar antara aplikasi: kualitas perangkat lunak) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: kualitas perangkat lunak) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak) dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem TDD berirama merah-hijau-refaktor sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Pada akhir subbab, pembaca sanggup membedakan aplikasi: kualitas perangkat lunak) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: kualitas perangkat lunak) dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright". Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi: kualitas perangkat lunak) dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini; Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah; Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata; Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tools: Jest dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tools: Jest, Pytest, Cypress, Playwright meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Ke depan, hasilnya diteruskan ke "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tools: Jest — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tools: Jest dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: Postman dan REST Assured mengotomasi uji API. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem cakupan kode bukan kualitas assertion pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tools: Jest, Pytest, Cypress, Playwright rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tools: Jest dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tools: Jest, Pytest, Cypress, Playwright rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tools: Jest tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok kegagalan model tools: Jest pada subbab ini</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem cakupan kode bukan kualitas assertion diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tools: Jest — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tools: Jest dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: cakupan kode bukan kualitas assertion. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Pada akhir subbab, pembaca sanggup membedakan tools: Jest dari pytest dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tools: Jest dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tools: Jest, Pytest, Cypress, Playwright dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tools: Jest, Pytest, Cypress, Playwright bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tools: Jest, Pytest, Cypress, Playwright dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright diambil kasus yang memuat tools: Jest, lalu tools: Jest, Pytest, Cypress, Playwright dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tools: Jest dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tools: Jest, Pytest, Cypress, Playwright harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tools: Jest, Pytest, Cypress, Playwright, kekeliruan khas pembaca adalah tertukar antara tools: Jest dan pytest, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright. Pada akhir subbab, pembaca sanggup membedakan tools: Jest dari pytest dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tools: Jest dalam pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: cakupan kode bukan kualitas assertion. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem Postman dan REST Assured mengotomasi uji API diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar tools: Jest, Pytest, Cypress, Playwright untuk dipakai pada bab berikutnya, "Mekanisme di balik tools: Jest, Pytest, Cypress, Playwright". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mekanisme di balik tools: Jest, Pytest, Cypress, Playwright</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright; Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah; Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata; Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik tools: Jest, Pytest, Cypress, Playwright sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tools: Jest tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok hubungan dasar tools: Jest pada subbab ini</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tools: Jest, Pytest, Cypress, Playwright dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tools: Jest, Pytest, Cypress, Playwright bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tools: Jest, Pytest, Cypress, Playwright dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik tools: Jest, Pytest, Cypress, Playwright diambil kasus yang memuat tools: Jest, lalu tools: Jest, Pytest, Cypress, Playwright dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tools: Jest dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tools: Jest, Pytest, Cypress, Playwright harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Ruang subbab berikutnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tools: Jest, Pytest, Cypress, Playwright meletakkan bekal bagi seluruh rangkaian mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Ke depan, hasilnya diteruskan ke "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan mekanisme di balik tools: Jest, Pytest, Cypress, Playwright dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tools: Jest, Pytest, Cypress, Playwright, kekeliruan khas pembaca adalah tertukar antara tools: Jest dan pytest, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tools: Jest dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tools: Jest, Pytest, Cypress, Playwright ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (mock dan stub mengisolasi unit yang diuji); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tools: Jest dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tools: Jest, Pytest, Cypress, Playwright dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tools: Jest, Pytest, Cypress, Playwright bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tools: Jest, Pytest, Cypress, Playwright dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik tools: Jest, Pytest, Cypress, Playwright diambil kasus yang memuat tools: Jest, lalu tools: Jest, Pytest, Cypress, Playwright dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tools: Jest dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tools: Jest, Pytest, Cypress, Playwright harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan mekanisme di balik tools: Jest, Pytest, Cypress, Playwright dengan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tools: Jest, Pytest, Cypress, Playwright, kekeliruan khas pembaca adalah tertukar antara tools: Jest dan pytest, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Pada akhir subbab, pembaca sanggup membedakan tools: Jest dari pytest dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok kegagalan model tools: Jest pada subbab ini</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem cakupan kode bukan kualitas assertion pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem Postman dan REST Assured mengotomasi uji API; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tools: Jest dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tools: Jest — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tools: Jest dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem cakupan kode bukan kualitas assertion diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik tools: Jest, Pytest, Cypress, Playwright untuk dipakai pada bab berikutnya, "Tools: Jest, Pytest, Cypress, Playwright". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem mock dan stub mengisolasi unit yang diuji dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tools: Jest, Pytest, Cypress, Playwright ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (TDD berirama merah-hijau-refaktor); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Tools: Jest, Pytest, Cypress, Playwright</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung tools: Jest, Pytest, Cypress, Playwright; Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright; Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tools: Jest, Pytest, Cypress, Playwright sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tools: Jest dalam tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tools: Jest, Pytest, Cypress, Playwright. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tools: Jest, Pytest, Cypress, Playwright meletakkan bekal bagi seluruh rangkaian tools: Jest, Pytest, Cypress, Playwright. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem mock dan stub mengisolasi unit yang diuji; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tools: Jest pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem mock dan stub mengisolasi unit yang diuji dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok kegagalan model tools: Jest pada subbab ini</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tools: Jest dalam tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem mock dan stub mengisolasi unit yang diuji; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian tools: Jest, Pytest, Cypress, Playwright. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tools: Jest tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tools: Jest dalam tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: Postman dan REST Assured mengotomasi uji API. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tools: Jest, Pytest, Cypress, Playwright untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi: kualitas perangkat lunak)". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk aplikasi: kualitas perangkat lunak)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak); Salah tafsir yang lazim mengenai aplikasi: kualitas perangkat lunak); Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak); Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi: kualitas perangkat lunak) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian model teoretis untuk aplikasi: kualitas perangkat lunak). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: kualitas perangkat lunak) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi: kualitas perangkat lunak)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: kualitas perangkat lunak) pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: kualitas perangkat lunak), dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: kualitas perangkat lunak).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: kualitas perangkat lunak), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: kualitas perangkat lunak) yang memuat aplikasi: kualitas perangkat lunak): diketahui dan ditanyakan ditulis lebih dulu, pakem TDD berirama merah-hijau-refaktor diterapkan pada aplikasi: kualitas perangkat lunak) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: kualitas perangkat lunak) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: kualitas perangkat lunak), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: kualitas perangkat lunak) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi: kualitas perangkat lunak). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian model teoretis untuk aplikasi: kualitas perangkat lunak). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: kualitas perangkat lunak) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: kualitas perangkat lunak) dalam model teoretis untuk aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: kualitas perangkat lunak), dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: kualitas perangkat lunak).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: kualitas perangkat lunak), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: kualitas perangkat lunak) yang memuat aplikasi: kualitas perangkat lunak): diketahui dan ditanyakan ditulis lebih dulu, pakem TDD berirama merah-hijau-refaktor diterapkan pada aplikasi: kualitas perangkat lunak) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: kualitas perangkat lunak) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: kualitas perangkat lunak), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: kualitas perangkat lunak) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (mock dan stub mengisolasi unit yang diuji); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian model teoretis untuk aplikasi: kualitas perangkat lunak). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: kualitas perangkat lunak) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak) dalam model teoretis untuk aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: kualitas perangkat lunak) sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: kualitas perangkat lunak) diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: kualitas perangkat lunak) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: kualitas perangkat lunak) dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada aplikasi: kualitas perangkat lunak), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: kualitas perangkat lunak) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: kualitas perangkat lunak) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: kualitas perangkat lunak) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian model teoretis untuk aplikasi: kualitas perangkat lunak). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: kualitas perangkat lunak) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak) dalam model teoretis untuk aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: kualitas perangkat lunak) dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian model teoretis untuk aplikasi: kualitas perangkat lunak). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: kualitas perangkat lunak) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak) dalam model teoretis untuk aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: kualitas perangkat lunak), dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: kualitas perangkat lunak).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: kualitas perangkat lunak), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: kualitas perangkat lunak) yang memuat aplikasi: kualitas perangkat lunak): diketahui dan ditanyakan ditulis lebih dulu, pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung diterapkan pada aplikasi: kualitas perangkat lunak) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: kualitas perangkat lunak) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: kualitas perangkat lunak), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: kualitas perangkat lunak) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: kualitas perangkat lunak) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (mock dan stub mengisolasi unit yang diuji); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian model teoretis untuk aplikasi: kualitas perangkat lunak). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: kualitas perangkat lunak) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: kualitas perangkat lunak) dalam model teoretis untuk aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi: kualitas perangkat lunak) untuk dipakai pada bab berikutnya, "Model teoretis untuk piramida testing". Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: kualitas perangkat lunak) dengan pakem Postman dan REST Assured mengotomasi uji API; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Model teoretis untuk piramida testing</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian piramida testing dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar piramida testing; Bukti, data, dan contoh pendukung piramida testing; Penerapan piramida testing pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk piramida testing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian piramida testing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian model teoretis untuk piramida testing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian piramida testing dalam model teoretis untuk piramida testing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: cakupan kode bukan kualitas assertion. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem Postman dan REST Assured mengotomasi uji API diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk piramida testing. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, piramida testing meletakkan bekal bagi seluruh rangkaian model teoretis untuk piramida testing. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian model teoretis untuk piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk piramida testing</li>
    <li>Pokok hubungan dasar piramida testing pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk piramida testing. Ruang subbab sebelumnya ("Pengertian piramida testing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian piramida testing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem mock dan stub mengisolasi unit yang diuji dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada piramida testing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (TDD berirama merah-hijau-refaktor); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian model teoretis untuk piramida testing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk piramida testing</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung piramida testing pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk piramida testing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: cakupan kode bukan kualitas assertion. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem TDD berirama merah-hijau-refaktor diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk piramida testing. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar piramida testing") dan subbab berikutnya ("Penerapan piramida testing pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan piramida testing pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem mock dan stub mengisolasi unit yang diuji dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan piramida testing pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian model teoretis untuk piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan piramida testing pada kasus nyata dalam model teoretis untuk piramida testing</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem cakupan kode bukan kualitas assertion diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk piramida testing. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung piramida testing") dan subbab berikutnya ("Batas keabsahan dan kegagalan model piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada piramida testing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian model teoretis untuk piramida testing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk piramida testing</li>
    <li>Pokok kegagalan model piramida testing pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: cakupan kode bukan kualitas assertion. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem TDD berirama merah-hijau-refaktor sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk piramida testing. Ruang subbab sebelumnya ("Penerapan piramida testing pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan piramida testing pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan model teoretis untuk piramida testing dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian model teoretis untuk piramida testing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait piramida testing dalam model teoretis untuk piramida testing</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem cakupan kode bukan kualitas assertion pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model piramida testing") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem Postman dan REST Assured mengotomasi uji API; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian model teoretis untuk piramida testing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan piramida testing dalam model teoretis untuk piramida testing</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem TDD berirama merah-hijau-refaktor diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk piramida testing. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk piramida testing untuk dipakai pada bab berikutnya, "Keterkaitan piramida testing dengan bahasan lain di buku ini". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada piramida testing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Postman dan REST Assured mengotomasi uji API); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Keterkaitan piramida testing dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar piramida testing; Bukti, data, dan contoh pendukung piramida testing; Penerapan piramida testing pada kasus nyata; Batas keabsahan dan kegagalan model piramida testing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan piramida testing dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan piramida testing dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar piramida testing pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada keterkaitan piramida testing dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan piramida testing dengan bahasan lain di buku ini diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem cakupan kode bukan kualitas assertion sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, piramida testing meletakkan bekal bagi seluruh rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan keterkaitan piramida testing dengan bahasan lain di buku ini dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada piramida testing, kekeliruan khas pembaca adalah tertukar antara piramida testing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan piramida testing dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung piramida testing pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan piramida testing dengan bahasan lain di buku ini diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem cakupan kode bukan kualitas assertion sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar piramida testing") dan subbab berikutnya ("Penerapan piramida testing pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan piramida testing pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan keterkaitan piramida testing dengan bahasan lain di buku ini dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan piramida testing pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan piramida testing pada kasus nyata dalam keterkaitan piramida testing dengan bahasan lain di buku ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: mock dan stub mengisolasi unit yang diuji. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan piramida testing dengan bahasan lain di buku ini diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem TDD berirama merah-hijau-refaktor sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung piramida testing") dan subbab berikutnya ("Batas keabsahan dan kegagalan model piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan keterkaitan piramida testing dengan bahasan lain di buku ini dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada piramida testing, kekeliruan khas pembaca adalah tertukar antara piramida testing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan piramida testing dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model piramida testing pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan piramida testing dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan piramida testing pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan piramida testing pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem cakupan kode bukan kualitas assertion; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang piramida testing dalam keterkaitan piramida testing dengan bahasan lain di buku ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan piramida testing dengan bahasan lain di buku ini diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan piramida testing dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model piramida testing") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan keterkaitan piramida testing dengan bahasan lain di buku ini dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan piramida testing dalam keterkaitan piramida testing dengan bahasan lain di buku ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan piramida testing dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: cakupan kode bukan kualitas assertion. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan piramida testing dengan bahasan lain di buku ini diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang piramida testing") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan keterkaitan piramida testing dengan bahasan lain di buku ini dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada piramida testing, kekeliruan khas pembaca adalah tertukar antara piramida testing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian keterkaitan piramida testing dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam piramida testing dalam keterkaitan piramida testing dengan bahasan lain di buku ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan piramida testing dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan piramida testing dengan bahasan lain di buku ini yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem Postman dan REST Assured mengotomasi uji API diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan piramida testing dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan piramida testing dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi di industri". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas keabsahan uraian tentang aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di industri; Penerapan aplikasi di industri pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: Postman dan REST Assured mengotomasi uji API. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem TDD berirama merah-hijau-refaktor pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi di industri. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — Postman dan REST Assured mengotomasi uji API. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem cakupan kode bukan kualitas assertion sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: Postman dan REST Assured mengotomasi uji API. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem TDD berirama merah-hijau-refaktor; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem TDD berirama merah-hijau-refaktor pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi di industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem mock dan stub mengisolasi unit yang diuji, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi di industri untuk dipakai pada bab berikutnya, "Pendalaman: piramida testing". Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem Postman dan REST Assured mengotomasi uji API; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pendalaman: piramida testing</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian piramida testing dan kedudukannya dalam bab ini; Mekanisme piramida testing langkah demi langkah; Bukti, data, dan contoh pendukung piramida testing; Batas keabsahan dan kegagalan model piramida testing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: piramida testing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian piramida testing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian pendalaman: piramida testing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian piramida testing dalam pendalaman: piramida testing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada pendalaman: piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: piramida testing. Ruang subbab berikutnya ("Mekanisme piramida testing langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, piramida testing meletakkan bekal bagi seluruh rangkaian pendalaman: piramida testing. Ke depan, hasilnya diteruskan ke "Mekanisme piramida testing langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme piramida testing langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian pendalaman: piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme piramida testing langkah demi langkah dalam pendalaman: piramida testing</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem cakupan kode bukan kualitas assertion pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: piramida testing. Ruang subbab sebelumnya ("Pengertian piramida testing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian piramida testing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada piramida testing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: piramida testing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem TDD berirama merah-hijau-refaktor, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian pendalaman: piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: piramida testing</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung piramida testing pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: mock dan stub mengisolasi unit yang diuji. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem cakupan kode bukan kualitas assertion sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme piramida testing langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme piramida testing langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan pendalaman: piramida testing dengan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian pendalaman: piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: piramida testing</li>
    <li>Pokok kegagalan model piramida testing pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem Postman dan REST Assured mengotomasi uji API pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung piramida testing") dan subbab berikutnya ("Pertanyaan terbuka terkait piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem TDD berirama merah-hijau-refaktor; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian pendalaman: piramida testing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait piramida testing dalam pendalaman: piramida testing</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: piramida testing. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model piramida testing") dan subbab berikutnya ("Sejarah singkat pemahaman tentang piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian pendalaman: piramida testing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang piramida testing dalam pendalaman: piramida testing</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada pendalaman: piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: cakupan kode bukan kualitas assertion. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: piramida testing. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait piramida testing") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan pendalaman: piramida testing dengan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian pendalaman: piramida testing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam piramida testing dalam pendalaman: piramida testing</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada pendalaman: piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: piramida testing. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: piramida testing untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi: kualitas perangkat lunak)". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai aplikasi: kualitas perangkat lunak)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak); Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak); Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi: kualitas perangkat lunak). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi: kualitas perangkat lunak) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: kualitas perangkat lunak) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak)</li>
    <li>Pokok hubungan dasar aplikasi: kualitas perangkat lunak) pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: kualitas perangkat lunak) sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: kualitas perangkat lunak) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: kualitas perangkat lunak), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: kualitas perangkat lunak) diringkas oleh pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: kualitas perangkat lunak) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: kualitas perangkat lunak) dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada aplikasi: kualitas perangkat lunak), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: kualitas perangkat lunak) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: kualitas perangkat lunak) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: kualitas perangkat lunak) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: kualitas perangkat lunak) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: kualitas perangkat lunak) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Postman dan REST Assured mengotomasi uji API, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Pada akhir subbab, pembaca sanggup membedakan aplikasi: kualitas perangkat lunak) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: kualitas perangkat lunak) pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: kualitas perangkat lunak) sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: kualitas perangkat lunak) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: kualitas perangkat lunak), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: kualitas perangkat lunak) diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: kualitas perangkat lunak) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: kualitas perangkat lunak) dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada aplikasi: kualitas perangkat lunak), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: kualitas perangkat lunak) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: kualitas perangkat lunak) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: kualitas perangkat lunak) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: kualitas perangkat lunak) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: kualitas perangkat lunak) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: kualitas perangkat lunak) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: kualitas perangkat lunak) dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: kualitas perangkat lunak), kekeliruan khas pembaca adalah tertukar antara aplikasi: kualitas perangkat lunak) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: kualitas perangkat lunak) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak)</li>
    <li>Pokok kegagalan model aplikasi: kualitas perangkat lunak) pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: kualitas perangkat lunak) sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: kualitas perangkat lunak) diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: kualitas perangkat lunak) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: kualitas perangkat lunak) dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada aplikasi: kualitas perangkat lunak), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: kualitas perangkat lunak) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: kualitas perangkat lunak) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: kualitas perangkat lunak) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem TDD berirama merah-hijau-refaktor; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: kualitas perangkat lunak) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: kualitas perangkat lunak) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak) dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: kualitas perangkat lunak) dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Pada akhir subbab, pembaca sanggup membedakan aplikasi: kualitas perangkat lunak) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak) dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: kualitas perangkat lunak) dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi: kualitas perangkat lunak) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: kualitas perangkat lunak) bertumpu pada pakem kelompok ini: mock dan stub mengisolasi unit yang diuji. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: kualitas perangkat lunak) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: kualitas perangkat lunak) diambil kasus yang memuat aplikasi: kualitas perangkat lunak), lalu aplikasi: kualitas perangkat lunak) dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: kualitas perangkat lunak) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: kualitas perangkat lunak) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: kualitas perangkat lunak) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: kualitas perangkat lunak) dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: kualitas perangkat lunak), kekeliruan khas pembaca adalah tertukar antara aplikasi: kualitas perangkat lunak) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: kualitas perangkat lunak) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: kualitas perangkat lunak). Pada akhir subbab, pembaca sanggup membedakan aplikasi: kualitas perangkat lunak) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: kualitas perangkat lunak) dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: kualitas perangkat lunak), dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi: kualitas perangkat lunak)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: kualitas perangkat lunak) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: kualitas perangkat lunak).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: kualitas perangkat lunak), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: kualitas perangkat lunak) yang memuat aplikasi: kualitas perangkat lunak): diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada aplikasi: kualitas perangkat lunak) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: kualitas perangkat lunak) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: kualitas perangkat lunak), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: kualitas perangkat lunak). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: kualitas perangkat lunak)" sebagai bekal masuk; tanpa bekal itu, aplikasi: kualitas perangkat lunak) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi: kualitas perangkat lunak) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai piramida testing". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Bukti dan data mengenai piramida testing</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian piramida testing dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar piramida testing; Bukti, data, dan contoh pendukung piramida testing; Sejarah singkat pemahaman tentang piramida testing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai piramida testing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian piramida testing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian bukti dan data mengenai piramida testing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian piramida testing dalam bukti dan data mengenai piramida testing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai piramida testing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem TDD berirama merah-hijau-refaktor sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, piramida testing meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai piramida testing. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai piramida testing dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian bukti dan data mengenai piramida testing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai piramida testing</li>
    <li>Pokok hubungan dasar piramida testing pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai piramida testing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian piramida testing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian piramida testing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai piramida testing dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada piramida testing, kekeliruan khas pembaca adalah tertukar antara piramida testing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian bukti dan data mengenai piramida testing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai piramida testing</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung piramida testing pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem cakupan kode bukan kualitas assertion pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai piramida testing. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar piramida testing") dan subbab berikutnya ("Sejarah singkat pemahaman tentang piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian bukti dan data mengenai piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang piramida testing dalam bukti dan data mengenai piramida testing</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai piramida testing. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung piramida testing") dan subbab berikutnya ("Sintesis sementara mengenai piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian bukti dan data mengenai piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai piramida testing dalam bukti dan data mengenai piramida testing</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: mock dan stub mengisolasi unit yang diuji. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem TDD berirama merah-hijau-refaktor sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai piramida testing untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di industri". Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai piramida testing dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Model teoretis untuk aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri; Mekanisme aplikasi di industri langkah demi langkah; Penerapan aplikasi di industri pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem Postman dan REST Assured mengotomasi uji API pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di industri. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: cakupan kode bukan kualitas assertion. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (cakupan kode bukan kualitas assertion); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — TDD berirama merah-hijau-refaktor. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: cakupan kode bukan kualitas assertion. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Postman dan REST Assured mengotomasi uji API); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem mock dan stub mengisolasi unit yang diuji dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri dengan pakem Postman dan REST Assured mengotomasi uji API; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di industri untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi di industri". Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Besaran dan hubungan kunci pada aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Penerapan aplikasi di industri pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri; Salah tafsir yang lazim mengenai aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam besaran dan hubungan kunci pada aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: cakupan kode bukan kualitas assertion. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi di industri. Ruang subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi di industri. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem mock dan stub mengisolasi unit yang diuji; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam besaran dan hubungan kunci pada aplikasi di industri</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem cakupan kode bukan kualitas assertion diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi di industri. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi di industri dengan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam besaran dan hubungan kunci pada aplikasi di industri</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — TDD berirama merah-hijau-refaktor. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi di industri dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam besaran dan hubungan kunci pada aplikasi di industri</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: cakupan kode bukan kualitas assertion. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem Postman dan REST Assured mengotomasi uji API pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi di industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam besaran dan hubungan kunci pada aplikasi di industri</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem TDD berirama merah-hijau-refaktor pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi di industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam besaran dan hubungan kunci pada aplikasi di industri</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: cakupan kode bukan kualitas assertion. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi di industri untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar pengujian (unit, integration, e2e; Bukti, data, dan contoh pendukung pengujian (unit, integration, e2e; Batas keabsahan dan kegagalan model pengujian (unit, integration, e2e; Salah tafsir yang lazim mengenai pengujian (unit, integration, e2e. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengujian (unit — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e</li>
    <li>Pokok hubungan dasar pengujian (unit pada subbab ini</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengujian (unit, integration, e2e, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — pengujian (unit; integration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengujian (unit, integration, e2e.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengujian (unit, integration, e2e, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e yang memuat pengujian (unit: diketahui dan ditanyakan ditulis lebih dulu, pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung diterapkan pada pengujian (unit, integration, e2e baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengujian (unit diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengujian (unit, integration, e2e, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengujian (unit, integration, e2e meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pengujian (unit, integration, e2e ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (mock dan stub mengisolasi unit yang diuji); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengujian (unit — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pengujian (unit pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengujian (unit, integration, e2e dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — pengujian (unit; integration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengujian (unit, integration, e2e bertumpu pada pakem kelompok ini: mock dan stub mengisolasi unit yang diuji. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengujian (unit, integration, e2e dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e diambil kasus yang memuat pengujian (unit, lalu pengujian (unit, integration, e2e dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengujian (unit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengujian (unit, integration, e2e harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengujian (unit — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e</li>
    <li>Pokok kegagalan model pengujian (unit pada subbab ini</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengujian (unit, integration, e2e dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Istilah penyusunnya — pengujian (unit; integration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengujian (unit, integration, e2e bertumpu pada pakem kelompok ini: mock dan stub mengisolasi unit yang diuji. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengujian (unit, integration, e2e dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e diambil kasus yang memuat pengujian (unit, lalu pengujian (unit, integration, e2e dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengujian (unit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengujian (unit, integration, e2e harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pengujian (unit, integration, e2e") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengujian (unit tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pengujian (unit dalam perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengujian (unit, integration, e2e dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Unsur istilah yang menyusunnya (pengujian (unit; integration) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengujian (unit, integration, e2e bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengujian (unit, integration, e2e dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e diambil kasus yang memuat pengujian (unit, lalu pengujian (unit, integration, e2e dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengujian (unit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengujian (unit, integration, e2e harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pengujian (unit, integration, e2e") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengujian (unit, integration, e2e, kekeliruan khas pembaca adalah tertukar antara pengujian (unit dan integration, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengujian (unit tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pengujian (unit dalam perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengujian (unit, integration, e2e dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Unsur istilah yang menyusunnya (pengujian (unit; integration) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengujian (unit, integration, e2e bertumpu pada pakem kelompok ini: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengujian (unit, integration, e2e dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e diambil kasus yang memuat pengujian (unit, lalu pengujian (unit, integration, e2e dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengujian (unit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengujian (unit, integration, e2e harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e untuk dipakai pada bab berikutnya, "Studi kasus: piramida testing pada sistem nyata". Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami pengujian (unit, integration, e2e dengan pakem Postman dan REST Assured mengotomasi uji API; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengujian (unit, integration, e2e, kekeliruan khas pembaca adalah tertukar antara pengujian (unit dan integration, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus: piramida testing pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian piramida testing dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar piramida testing; Mekanisme piramida testing langkah demi langkah; Batas keabsahan dan kegagalan model piramida testing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: piramida testing pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian piramida testing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian studi kasus: piramida testing pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian piramida testing dalam studi kasus: piramida testing pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: piramida testing pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: piramida testing pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, piramida testing meletakkan bekal bagi seluruh rangkaian studi kasus: piramida testing pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem Postman dan REST Assured mengotomasi uji API; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian studi kasus: piramida testing pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: piramida testing pada sistem nyata</li>
    <li>Pokok hubungan dasar piramida testing pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada studi kasus: piramida testing pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem TDD berirama merah-hijau-refaktor pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: piramida testing pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian piramida testing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme piramida testing langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian piramida testing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme piramida testing langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem Postman dan REST Assured mengotomasi uji API; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada piramida testing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: piramida testing pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem mock dan stub mengisolasi unit yang diuji, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme piramida testing langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian studi kasus: piramida testing pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme piramida testing langkah demi langkah dalam studi kasus: piramida testing pada sistem nyata</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: piramida testing pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: piramida testing pada sistem nyata diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: piramida testing pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar piramida testing") dan subbab berikutnya ("Batas keabsahan dan kegagalan model piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan studi kasus: piramida testing pada sistem nyata dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada piramida testing, kekeliruan khas pembaca adalah tertukar antara piramida testing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian studi kasus: piramida testing pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil piramida testing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: piramida testing pada sistem nyata</li>
    <li>Pokok kegagalan model piramida testing pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: piramida testing pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: piramida testing pada sistem nyata diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: piramida testing pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme piramida testing langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme piramida testing langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan studi kasus: piramida testing pada sistem nyata dengan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian studi kasus: piramida testing pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam piramida testing dalam studi kasus: piramida testing pada sistem nyata</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: piramida testing pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: piramida testing pada sistem nyata yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem cakupan kode bukan kualitas assertion diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: piramida testing pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model piramida testing") dan subbab berikutnya ("Sintesis sementara mengenai piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian studi kasus: piramida testing pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok piramida testing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai piramida testing dalam studi kasus: piramida testing pada sistem nyata</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: piramida testing pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: piramida testing pada sistem nyata yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem Postman dan REST Assured mengotomasi uji API diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: piramida testing pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: piramida testing pada sistem nyata untuk dipakai pada bab berikutnya, "Bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright". Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright; Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah; Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tools: Jest tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tools: Jest dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Istilah penyusunnya — tools: Jest; pytest; cypress — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem cakupan kode bukan kualitas assertion pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tools: Jest, Pytest, Cypress, Playwright meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem Postman dan REST Assured mengotomasi uji API; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok hubungan dasar tools: Jest pada subbab ini</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tools: Jest, Pytest, Cypress, Playwright, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: TDD berirama merah-hijau-refaktor. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tools: Jest, Pytest, Cypress, Playwright.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright yang memuat tools: Jest: diketahui dan ditanyakan ditulis lebih dulu, pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung diterapkan pada tools: Jest, Pytest, Cypress, Playwright baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tools: Jest diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tools: Jest, Pytest, Cypress, Playwright, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tools: Jest, Pytest, Cypress, Playwright dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tools: Jest, Pytest, Cypress, Playwright ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Postman dan REST Assured mengotomasi uji API); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Pada akhir subbab, pembaca sanggup membedakan tools: Jest dari pytest dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tools: Jest dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tools: Jest, Pytest, Cypress, Playwright dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — tools: Jest; pytest; cypress — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tools: Jest, Pytest, Cypress, Playwright bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tools: Jest, Pytest, Cypress, Playwright dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright diambil kasus yang memuat tools: Jest, lalu tools: Jest, Pytest, Cypress, Playwright dikerjakan mengikuti pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tools: Jest dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tools: Jest, Pytest, Cypress, Playwright harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright") dan subbab berikutnya ("Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tools: Jest, Pytest, Cypress, Playwright" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tools: Jest, Pytest, Cypress, Playwright, kekeliruan khas pembaca adalah tertukar antara tools: Jest dan pytest, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tools: Jest dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tools: Jest, Pytest, Cypress, Playwright langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem TDD berirama merah-hijau-refaktor; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tools: Jest, Pytest, Cypress, Playwright rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Postman dan REST Assured mengotomasi uji API, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam tools: Jest, Pytest, Cypress, Playwright</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tools: Jest, Pytest, Cypress, Playwright secara tepat dalam rangkaian bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tools: Jest dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tools: Jest dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright</li>
    <li>Pokok pytest pada subbab ini</li>
    <li>Pokok cypress pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tools: Jest, Pytest, Cypress, Playwright sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Unsur istilah yang menyusunnya (tools: Jest; pytest; cypress) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tools: Jest, Pytest, Cypress, Playwright diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tools: Jest, Pytest, Cypress, Playwright pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tools: Jest dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada tools: Jest, Pytest, Cypress, Playwright, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tools: Jest yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tools: Jest, Pytest, Cypress, Playwright dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright. Ruang subbab sebelumnya ("Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tools: Jest, Pytest, Cypress, Playwright pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tools: Jest, Pytest, Cypress, Playwright kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai tools: Jest, Pytest, Cypress, Playwright untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi di industri". Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem cakupan kode bukan kualitas assertion; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tools: Jest, Pytest, Cypress, Playwright sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Perbandingan pendekatan dalam memahami aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri; Penerapan aplikasi di industri pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri; Perbandingan dengan pendekatan lain dalam aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: Postman dan REST Assured mengotomasi uji API. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi di industri. Ruang subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi di industri. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di industri dengan pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam perbandingan pendekatan dalam memahami aplikasi di industri</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: TDD berirama merah-hijau-refaktor. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi di industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami aplikasi di industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem TDD berirama merah-hijau-refaktor, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: cakupan kode bukan kualitas assertion. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam perbandingan pendekatan dalam memahami aplikasi di industri</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem cakupan kode bukan kualitas assertion pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam perbandingan pendekatan dalam memahami aplikasi di industri</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi di industri. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi di industri untuk dipakai pada bab berikutnya, "Pendalaman: pengujian (unit, integration, e2e". Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di industri dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pendalaman: pengujian (unit, integration, e2e</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian pengujian (unit, integration, e2e dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e; Penerapan pengujian (unit, integration, e2e pada kasus nyata; Pertanyaan terbuka terkait pengujian (unit, integration, e2e. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: pengujian (unit, integration, e2e sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pengujian (unit, integration, e2e dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian pendalaman: pengujian (unit, integration, e2e. Pada akhir subbab, pembaca sanggup membedakan pengujian (unit dari integration dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: pengujian (unit, integration, e2e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pengujian (unit dalam pendalaman: pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengujian (unit, integration, e2e dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — pengujian (unit; integration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: pengujian (unit, integration, e2e, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengujian (unit, integration, e2e bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengujian (unit, integration, e2e dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pengujian (unit, integration, e2e diambil kasus yang memuat pengujian (unit, lalu pengujian (unit, integration, e2e dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengujian (unit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengujian (unit, integration, e2e harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: pengujian (unit, integration, e2e. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengujian (unit, integration, e2e meletakkan bekal bagi seluruh rangkaian pendalaman: pengujian (unit, integration, e2e. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan pendalaman: pengujian (unit, integration, e2e dengan pakem Postman dan REST Assured mengotomasi uji API; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian pendalaman: pengujian (unit, integration, e2e. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengujian (unit tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: pengujian (unit, integration, e2e</li>
    <li>Pokok hubungan dasar pengujian (unit pada subbab ini</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengujian (unit, integration, e2e sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — pengujian (unit; integration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: pengujian (unit, integration, e2e, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengujian (unit, integration, e2e diringkas oleh pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengujian (unit, integration, e2e pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengujian (unit dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada pengujian (unit, integration, e2e, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengujian (unit yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengujian (unit, integration, e2e dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pengujian (unit, integration, e2e dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian pengujian (unit, integration, e2e dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan pengujian (unit, integration, e2e pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pengujian (unit, integration, e2e dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pengujian (unit, integration, e2e pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem cakupan kode bukan kualitas assertion; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengujian (unit, integration, e2e sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengujian (unit, integration, e2e rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: pengujian (unit, integration, e2e. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem mock dan stub mengisolasi unit yang diuji, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan pengujian (unit, integration, e2e pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian pendalaman: pengujian (unit, integration, e2e. Pada akhir subbab, pembaca sanggup membedakan pengujian (unit dari integration dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: pengujian (unit, integration, e2e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pengujian (unit dalam pendalaman: pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Pokok e2e pada kasus nyata pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengujian (unit, integration, e2e dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Istilah penyusunnya — pengujian (unit; integration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: pengujian (unit, integration, e2e. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengujian (unit, integration, e2e bertumpu pada pakem kelompok ini: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengujian (unit, integration, e2e dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pengujian (unit, integration, e2e diambil kasus yang memuat pengujian (unit, lalu pengujian (unit, integration, e2e dikerjakan mengikuti pakem mock dan stub mengisolasi unit yang diuji sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengujian (unit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengujian (unit, integration, e2e harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pengujian (unit, integration, e2e. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e") dan subbab berikutnya ("Pertanyaan terbuka terkait pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan pendalaman: pengujian (unit, integration, e2e dengan pakem TDD berirama merah-hijau-refaktor; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengujian (unit, integration, e2e, kekeliruan khas pembaca adalah tertukar antara pengujian (unit dan integration, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian pendalaman: pengujian (unit, integration, e2e. Pada akhir subbab, pembaca sanggup membedakan pengujian (unit dari integration dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: pengujian (unit, integration, e2e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pengujian (unit dalam pendalaman: pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengujian (unit, integration, e2e sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Istilah penyusunnya — pengujian (unit; integration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: pengujian (unit, integration, e2e. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengujian (unit, integration, e2e diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengujian (unit, integration, e2e pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengujian (unit dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada pengujian (unit, integration, e2e, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengujian (unit yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengujian (unit, integration, e2e dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pengujian (unit, integration, e2e. Ruang subbab sebelumnya ("Penerapan pengujian (unit, integration, e2e pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pengujian (unit, integration, e2e pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem TDD berirama merah-hijau-refaktor; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengujian (unit, integration, e2e sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian pendalaman: pengujian (unit, integration, e2e. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengujian (unit dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pengujian (unit dalam pendalaman: pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengujian (unit, integration, e2e sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Istilah penyusunnya — pengujian (unit; integration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: pengujian (unit, integration, e2e. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengujian (unit, integration, e2e diringkas oleh pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengujian (unit, integration, e2e pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengujian (unit dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada pengujian (unit, integration, e2e, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengujian (unit yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengujian (unit, integration, e2e dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pengujian (unit, integration, e2e. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pengujian (unit, integration, e2e") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem TDD berirama merah-hijau-refaktor; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengujian (unit, integration, e2e sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian pendalaman: pengujian (unit, integration, e2e. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengujian (unit dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pengujian (unit dalam pendalaman: pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengujian (unit, integration, e2e dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — pengujian (unit; integration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: pengujian (unit, integration, e2e, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengujian (unit, integration, e2e bertumpu pada pakem kelompok ini: mock dan stub mengisolasi unit yang diuji. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengujian (unit, integration, e2e dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pengujian (unit, integration, e2e diambil kasus yang memuat pengujian (unit, lalu pengujian (unit, integration, e2e dikerjakan mengikuti pakem piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengujian (unit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengujian (unit, integration, e2e harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pengujian (unit, integration, e2e dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pengujian (unit, integration, e2e") dan subbab berikutnya ("Sintesis sementara mengenai pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pengujian (unit, integration, e2e", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan pendalaman: pengujian (unit, integration, e2e dengan pakem cakupan kode bukan kualitas assertion; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengujian (unit, integration, e2e, kekeliruan khas pembaca adalah tertukar antara pengujian (unit dan integration, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pengujian (unit, integration, e2e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengujian (unit, integration, e2e secara tepat dalam rangkaian pendalaman: pengujian (unit, integration, e2e. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengujian (unit — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pengujian (unit dalam pendalaman: pengujian (unit, integration, e2e</li>
    <li>Pokok integration pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengujian (unit, integration, e2e sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — pengujian (unit; integration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: pengujian (unit, integration, e2e, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengujian (unit, integration, e2e diringkas oleh pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengujian (unit, integration, e2e pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengujian (unit dari awal sampai akhir: rumusan soal, penerapan pakem mock dan stub mengisolasi unit yang diuji pada pengujian (unit, integration, e2e, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengujian (unit yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengujian (unit, integration, e2e dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: pengujian (unit, integration, e2e. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pengujian (unit, integration, e2e" sebagai bekal masuk; tanpa bekal itu, pengujian (unit, integration, e2e kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: pengujian (unit, integration, e2e untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada piramida testing". Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem Postman dan REST Assured mengotomasi uji API; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengujian (unit, integration, e2e sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Besaran dan hubungan kunci pada piramida testing</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar piramida testing; Bukti, data, dan contoh pendukung piramida testing; Batas keabsahan dan kegagalan model piramida testing; Pertanyaan terbuka terkait piramida testing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada piramida testing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian besaran dan hubungan kunci pada piramida testing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada piramida testing</li>
    <li>Pokok hubungan dasar piramida testing pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: cakupan kode bukan kualitas assertion. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem TDD berirama merah-hijau-refaktor sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada piramida testing. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, piramida testing meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada piramida testing. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada piramida testing dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada piramida testing, kekeliruan khas pembaca adalah tertukar antara piramida testing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian besaran dan hubungan kunci pada piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada piramida testing</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung piramida testing pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada piramida testing. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar piramida testing") dan subbab berikutnya ("Batas keabsahan dan kegagalan model piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian besaran dan hubungan kunci pada piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada piramida testing</li>
    <li>Pokok kegagalan model piramida testing pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: piramida testing dipahami mengikuti pakem kelompok Pengujian Perangkat Lunak dan QA — piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada piramida testing bertumpu pada pakem kelompok ini: TDD berirama merah-hijau-refaktor. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal piramida testing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada piramida testing diambil kasus yang memuat piramida testing, lalu piramida testing dikerjakan mengikuti pakem Postman dan REST Assured mengotomasi uji API sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data piramida testing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga piramida testing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung piramida testing") dan subbab berikutnya ("Pertanyaan terbuka terkait piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Perangkat Lunak, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada piramida testing dengan pakem mock dan stub mengisolasi unit yang diuji; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian besaran dan hubungan kunci pada piramida testing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait piramida testing dalam besaran dan hubungan kunci pada piramida testing</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Unsur istilah yang menyusunnya (piramida testing) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada piramida testing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem TDD berirama merah-hijau-refaktor diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada piramida testing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model piramida testing") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem cakupan kode bukan kualitas assertion dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian besaran dan hubungan kunci pada piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan piramida testing dalam besaran dan hubungan kunci pada piramida testing</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada piramida testing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: mock dan stub mengisolasi unit yang diuji. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada piramida testing. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait piramida testing") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada piramida testing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (mock dan stub mengisolasi unit yang diuji); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian besaran dan hubungan kunci pada piramida testing. Pada akhir subbab, pembaca sanggup membedakan piramida testing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada piramida testing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam piramida testing dalam besaran dan hubungan kunci pada piramida testing</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah piramida testing, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Istilah penyusunnya — piramida testing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada piramida testing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Postman dan REST Assured mengotomasi uji API. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks piramida testing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada piramida testing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada piramida testing yang memuat piramida testing: diketahui dan ditanyakan ditulis lebih dulu, pakem cakupan kode bukan kualitas assertion diterapkan pada piramida testing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada piramida testing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada piramida testing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada piramida testing. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan piramida testing") dan subbab berikutnya ("Sintesis sementara mengenai piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai piramida testing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai piramida testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan piramida testing secara tepat dalam rangkaian besaran dan hubungan kunci pada piramida testing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai piramida testing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai piramida testing dalam besaran dan hubungan kunci pada piramida testing</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti piramida testing sebagaimana dirumuskan pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — piramida testing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada piramida testing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur piramida testing diringkas oleh pakem kelompok berikut: cakupan kode bukan kualitas assertion. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi piramida testing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus piramida testing dari awal sampai akhir: rumusan soal, penerapan pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis pada piramida testing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data piramida testing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang piramida testing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada piramida testing. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam piramida testing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam piramida testing" sebagai bekal masuk; tanpa bekal itu, piramida testing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada piramida testing untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E". Kedudukan subbab ini pada cabang Rekayasa Perangkat Lunak ditopang oleh pakem mock dan stub mengisolasi unit yang diuji; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil piramida testing sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pengujian: Unit, Integration, dan E2E" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: mock dan stub mengisolasi unit yang diuji. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem Postman dan REST Assured mengotomasi uji API dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengujian Perangkat Lunak dan QA: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem mock dan stub mengisolasi unit yang diuji diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: pengujian: Unit, Integration, dan E2E. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Pengujian Perangkat Lunak dan QA. Pada peta cabang Rekayasa Perangkat Lunak, pokok ini bertumpu pada pakem TDD berirama merah-hijau-refaktor dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
