<h1>VFD (Variable Frequency Drive) untuk Motor AC</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> VFD block diagram (rectifier-DC link-inverter); V/Hz control; sensorless vector; encoder feedback; PID control; harmonic filter; aplikasi pompa dan fan. TIDAK membahas DC drive (dibahas di Buku 30, rumpun Penggerak Elektrik dan Kontrol Motor)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (vektor loop tertutup: akurasi torsi di atas 95%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem soft starter membatasi arus dan torsi saat start, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: VFD (Variable Frequency Drive) untuk Motor AC untuk dipakai pada bab berikutnya, "Model teoretis untuk v/Hz control". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Model teoretis untuk v/Hz control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian v/Hz control dan kedudukannya dalam bab ini; Mekanisme v/Hz control langkah demi langkah; Bukti, data, dan contoh pendukung v/Hz control; Penerapan v/Hz control pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk v/Hz control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian v/Hz control dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan v/Hz control secara tepat dalam rangkaian model teoretis untuk v/Hz control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok v/Hz control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian v/Hz control dalam model teoretis untuk v/Hz control</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti v/Hz control sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — v/Hz control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk v/Hz control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur v/Hz control diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi v/Hz control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus v/Hz control dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada v/Hz control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data v/Hz control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang v/Hz control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk v/Hz control dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme v/Hz control langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, v/Hz control meletakkan bekal bagi seluruh rangkaian model teoretis untuk v/Hz control. Ke depan, hasilnya diteruskan ke "Mekanisme v/Hz control langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil v/Hz control sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme v/Hz control langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan v/Hz control secara tepat dalam rangkaian model teoretis untuk v/Hz control. Pada akhir subbab, pembaca sanggup membedakan v/Hz control dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk v/Hz control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme v/Hz control langkah demi langkah dalam model teoretis untuk v/Hz control</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: v/Hz control dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — v/Hz control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk v/Hz control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada v/Hz control bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal v/Hz control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk v/Hz control diambil kasus yang memuat v/Hz control, lalu v/Hz control dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data v/Hz control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga v/Hz control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk v/Hz control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian v/Hz control dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung v/Hz control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian v/Hz control dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, v/Hz control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung v/Hz control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk v/Hz control dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada v/Hz control, kekeliruan khas pembaca adalah tertukar antara v/Hz control dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung v/Hz control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan v/Hz control secara tepat dalam rangkaian model teoretis untuk v/Hz control. Pada akhir subbab, pembaca sanggup membedakan v/Hz control dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk v/Hz control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk v/Hz control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung v/Hz control pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah v/Hz control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — v/Hz control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk v/Hz control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks v/Hz control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada v/Hz control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk v/Hz control yang memuat v/Hz control: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada v/Hz control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada v/Hz control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada v/Hz control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk v/Hz control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme v/Hz control langkah demi langkah") dan subbab berikutnya ("Penerapan v/Hz control pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme v/Hz control langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, v/Hz control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan v/Hz control pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan v/Hz control pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan v/Hz control secara tepat dalam rangkaian model teoretis untuk v/Hz control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok v/Hz control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan v/Hz control pada kasus nyata dalam model teoretis untuk v/Hz control</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah v/Hz control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — v/Hz control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk v/Hz control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks v/Hz control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada v/Hz control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk v/Hz control yang memuat v/Hz control: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada v/Hz control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada v/Hz control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada v/Hz control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk v/Hz control. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung v/Hz control") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan v/Hz control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung v/Hz control" sebagai bekal masuk; tanpa bekal itu, v/Hz control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan v/Hz control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada v/Hz control ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (VFD mengatur kecepatan lewat frekuensi dan tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan v/Hz control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan v/Hz control secara tepat dalam rangkaian model teoretis untuk v/Hz control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai v/Hz control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan v/Hz control dalam model teoretis untuk v/Hz control</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti v/Hz control sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (v/Hz control) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk v/Hz control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur v/Hz control diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi v/Hz control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus v/Hz control dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada v/Hz control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data v/Hz control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang v/Hz control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk v/Hz control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan v/Hz control pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam v/Hz control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan v/Hz control pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, v/Hz control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam v/Hz control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil v/Hz control sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada v/Hz control rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk v/Hz control. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam v/Hz control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan v/Hz control secara tepat dalam rangkaian model teoretis untuk v/Hz control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok v/Hz control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam v/Hz control dalam model teoretis untuk v/Hz control</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah v/Hz control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — v/Hz control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk v/Hz control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks v/Hz control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada v/Hz control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk v/Hz control yang memuat v/Hz control: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada v/Hz control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada v/Hz control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada v/Hz control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk v/Hz control. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan v/Hz control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan v/Hz control" sebagai bekal masuk; tanpa bekal itu, v/Hz control kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk v/Hz control untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami sensorless vector". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perbandingan pendekatan dalam memahami sensorless vector</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian sensorless vector dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sensorless vector; Bukti, data, dan contoh pendukung sensorless vector; Batas keabsahan dan kegagalan model sensorless vector. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami sensorless vector sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sensorless vector dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensorless vector secara tepat dalam rangkaian perbandingan pendekatan dalam memahami sensorless vector. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensorless vector — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sensorless vector dalam perbandingan pendekatan dalam memahami sensorless vector</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensorless vector dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — sensorless vector — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami sensorless vector, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensorless vector bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensorless vector dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami sensorless vector diambil kasus yang memuat sensorless vector, lalu sensorless vector dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensorless vector dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensorless vector harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami sensorless vector. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sensorless vector") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sensorless vector meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami sensorless vector. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sensorless vector", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami sensorless vector dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sensorless vector</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensorless vector secara tepat dalam rangkaian perbandingan pendekatan dalam memahami sensorless vector. Pada akhir subbab, pembaca sanggup membedakan sensorless vector dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami sensorless vector.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami sensorless vector</li>
    <li>Pokok hubungan dasar sensorless vector pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensorless vector, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — sensorless vector — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami sensorless vector, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensorless vector.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensorless vector, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami sensorless vector yang memuat sensorless vector: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada sensorless vector baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensorless vector diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensorless vector, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami sensorless vector. Ruang subbab sebelumnya ("Pengertian sensorless vector dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sensorless vector") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sensorless vector dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sensorless vector kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sensorless vector", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sensorless vector ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (soft starter membatasi arus dan torsi saat start); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sensorless vector</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensorless vector secara tepat dalam rangkaian perbandingan pendekatan dalam memahami sensorless vector. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sensorless vector tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami sensorless vector</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sensorless vector pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensorless vector, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — sensorless vector — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami sensorless vector. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensorless vector.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensorless vector, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami sensorless vector yang memuat sensorless vector: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada sensorless vector baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensorless vector diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensorless vector, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami sensorless vector. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sensorless vector") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sensorless vector") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sensorless vector" sebagai bekal masuk; tanpa bekal itu, sensorless vector kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sensorless vector", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sensorless vector</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensorless vector secara tepat dalam rangkaian perbandingan pendekatan dalam memahami sensorless vector. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sensorless vector tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami sensorless vector</li>
    <li>Pokok kegagalan model sensorless vector pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensorless vector, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — sensorless vector — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami sensorless vector. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensorless vector.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensorless vector, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami sensorless vector yang memuat sensorless vector: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada sensorless vector baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensorless vector diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensorless vector, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami sensorless vector. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sensorless vector") dan subbab berikutnya ("Pertanyaan terbuka terkait sensorless vector") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sensorless vector" sebagai bekal masuk; tanpa bekal itu, sensorless vector kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sensorless vector", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sensorless vector</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensorless vector secara tepat dalam rangkaian perbandingan pendekatan dalam memahami sensorless vector. Pada akhir subbab, pembaca sanggup membedakan sensorless vector dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami sensorless vector.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sensorless vector dalam perbandingan pendekatan dalam memahami sensorless vector</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sensorless vector sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — sensorless vector — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami sensorless vector. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sensorless vector diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sensorless vector pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sensorless vector dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada sensorless vector, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sensorless vector yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sensorless vector dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami sensorless vector dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sensorless vector") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sensorless vector") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sensorless vector" sebagai bekal masuk; tanpa bekal itu, sensorless vector kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sensorless vector", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sensorless vector sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sensorless vector</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensorless vector secara tepat dalam rangkaian perbandingan pendekatan dalam memahami sensorless vector. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sensorless vector tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sensorless vector dalam perbandingan pendekatan dalam memahami sensorless vector</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sensorless vector dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — sensorless vector — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami sensorless vector. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sensorless vector bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sensorless vector dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami sensorless vector diambil kasus yang memuat sensorless vector, lalu sensorless vector dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sensorless vector dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sensorless vector harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami sensorless vector. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sensorless vector") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sensorless vector") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sensorless vector" sebagai bekal masuk; tanpa bekal itu, sensorless vector kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sensorless vector", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami sensorless vector dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sensorless vector</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sensorless vector secara tepat dalam rangkaian perbandingan pendekatan dalam memahami sensorless vector. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sensorless vector — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sensorless vector dalam perbandingan pendekatan dalam memahami sensorless vector</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sensorless vector, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — sensorless vector — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami sensorless vector. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sensorless vector.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sensorless vector, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami sensorless vector yang memuat sensorless vector: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada sensorless vector baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sensorless vector diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sensorless vector, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami sensorless vector dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sensorless vector") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sensorless vector" sebagai bekal masuk; tanpa bekal itu, sensorless vector kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami sensorless vector untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada harmonic filter". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada harmonic filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme harmonic filter langkah demi langkah; Bukti, data, dan contoh pendukung harmonic filter; Penerapan harmonic filter pada kasus nyata; Batas keabsahan dan kegagalan model harmonic filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada harmonic filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme harmonic filter langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme harmonic filter langkah demi langkah dalam parameter penentu dan sensitivitasnya pada harmonic filter</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada harmonic filter dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic filter meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada harmonic filter</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic filter pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Ruang subbab sebelumnya ("Mekanisme harmonic filter langkah demi langkah") dan subbab berikutnya ("Penerapan harmonic filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme harmonic filter langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan harmonic filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan harmonic filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic filter pada kasus nyata dalam parameter penentu dan sensitivitasnya pada harmonic filter</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic filter") dan subbab berikutnya ("Batas keabsahan dan kegagalan model harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem soft starter membatasi arus dan torsi saat start, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada harmonic filter</li>
    <li>Pokok kegagalan model harmonic filter pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (harmonic filter) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada harmonic filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada harmonic filter diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada harmonic filter. Ruang subbab sebelumnya ("Penerapan harmonic filter pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada harmonic filter dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan harmonic filter dalam parameter penentu dan sensitivitasnya pada harmonic filter</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model harmonic filter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam harmonic filter dalam parameter penentu dan sensitivitasnya pada harmonic filter</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada harmonic filter. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan harmonic filter") dan subbab berikutnya ("Sintesis sementara mengenai harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada harmonic filter. Pada akhir subbab, pembaca sanggup membedakan harmonic filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada harmonic filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai harmonic filter dalam parameter penentu dan sensitivitasnya pada harmonic filter</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (harmonic filter) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada harmonic filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada harmonic filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada harmonic filter untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme aplikasi pompa dan fan langkah demi langkah; Penerapan aplikasi pompa dan fan pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi pompa dan fan; Sejarah singkat pemahaman tentang aplikasi pompa dan fan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi pompa dan fan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi pompa dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini</li>
    <li>Pokok fan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi pompa dan fan meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi pompa dan fan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi pompa dan fan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi pompa dan fan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi pompa dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini</li>
    <li>Pokok fan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme aplikasi pompa dan fan langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi pompa dan fan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi pompa dan fan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kendali skalar menjaga rasio V/f tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi pompa pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi pompa dan fan dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — aplikasi pompa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi pompa dan fan bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi pompa dan fan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi pompa, lalu aplikasi pompa dan fan dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi pompa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi pompa dan fan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi pompa dan fan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi pompa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi pompa dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi pompa dan fan dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — aplikasi pompa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi pompa dan fan bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi pompa dan fan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi pompa, lalu aplikasi pompa dan fan dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi pompa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi pompa dan fan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi pompa dan fan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi pompa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi pompa dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — aplikasi pompa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi pompa dan fan") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi pompa dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi pompa dan fan dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai encoder feedback". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai encoder feedback</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme encoder feedback langkah demi langkah; Bukti, data, dan contoh pendukung encoder feedback; Salah tafsir yang lazim mengenai encoder feedback; Sejarah singkat pemahaman tentang encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai encoder feedback sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme encoder feedback langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme encoder feedback langkah demi langkah dalam bukti dan data mengenai encoder feedback</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai encoder feedback. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada encoder feedback rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai encoder feedback. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai encoder feedback</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung encoder feedback pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai encoder feedback. Ruang subbab sebelumnya ("Mekanisme encoder feedback langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme encoder feedback langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai encoder feedback dalam bukti dan data mengenai encoder feedback</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai encoder feedback. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung encoder feedback") dan subbab berikutnya ("Sejarah singkat pemahaman tentang encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada encoder feedback rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai encoder feedback. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor loop tertutup: akurasi torsi di atas 95%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang encoder feedback dalam bukti dan data mengenai encoder feedback</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai encoder feedback. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai encoder feedback") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan encoder feedback dalam bukti dan data mengenai encoder feedback</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai encoder feedback untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada encoder feedback ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (soft starter membatasi arus dan torsi saat start); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter); Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter); Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Pada akhir subbab, pembaca sanggup membedakan VFD block diagram (rectifier-DC link-inverter) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian VFD block diagram (rectifier-DC link-inverter) dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem kendali skalar menjaga rasio V/f tetap diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, VFD block diagram (rectifier-DC link-inverter) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai VFD block diagram (rectifier-DC link-inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok hubungan dasar VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — VFD block diagram (rectifier-DC link-inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada VFD block diagram (rectifier-DC link-inverter), kekeliruan khas pembaca adalah tertukar antara VFD block diagram (rectifier-DC link-inverter) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Pada akhir subbab, pembaca sanggup membedakan VFD block diagram (rectifier-DC link-inverter) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil VFD block diagram (rectifier-DC link-inverter) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok kegagalan model VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil VFD block diagram (rectifier-DC link-inverter) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter) dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti VFD block diagram (rectifier-DC link-inverter) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur VFD block diagram (rectifier-DC link-inverter) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi VFD block diagram (rectifier-DC link-inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus VFD block diagram (rectifier-DC link-inverter) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada VFD block diagram (rectifier-DC link-inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data VFD block diagram (rectifier-DC link-inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang VFD block diagram (rectifier-DC link-inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil VFD block diagram (rectifier-DC link-inverter) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada VFD block diagram (rectifier-DC link-inverter) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter) dalam batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang VFD block diagram (rectifier-DC link-inverter) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada encoder feedback". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Parameter penentu dan sensitivitasnya pada encoder feedback</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian encoder feedback dan kedudukannya dalam bab ini; Mekanisme encoder feedback langkah demi langkah; Bukti, data, dan contoh pendukung encoder feedback; Batas keabsahan dan kegagalan model encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada encoder feedback sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian encoder feedback dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab berikutnya ("Mekanisme encoder feedback langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Ke depan, hasilnya diteruskan ke "Mekanisme encoder feedback langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada encoder feedback dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme encoder feedback langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme encoder feedback langkah demi langkah dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Pengertian encoder feedback dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian encoder feedback dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada encoder feedback dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung encoder feedback pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Mekanisme encoder feedback langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme encoder feedback langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Pokok kegagalan model encoder feedback pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung encoder feedback") dan subbab berikutnya ("Salah tafsir yang lazim mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model encoder feedback") dan subbab berikutnya ("Pertanyaan terbuka terkait encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada encoder feedback rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai encoder feedback") dan subbab berikutnya ("Sejarah singkat pemahaman tentang encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada encoder feedback untuk dipakai pada bab berikutnya, "Encoder feedback". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Encoder feedback</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui penerapan encoder feedback pada kasus nyata; Batas keabsahan dan kegagalan model encoder feedback; Salah tafsir yang lazim mengenai encoder feedback; Teknik pengukuran yang terkait dengan encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan encoder feedback sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan encoder feedback pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan encoder feedback pada kasus nyata dalam encoder feedback</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam encoder feedback. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian encoder feedback. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan encoder feedback dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam encoder feedback</li>
    <li>Pokok kegagalan model encoder feedback pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan encoder feedback pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan encoder feedback pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai encoder feedback dalam encoder feedback</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam encoder feedback. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model encoder feedback") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada encoder feedback ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (VFD mengatur kecepatan lewat frekuensi dan tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan encoder feedback dalam encoder feedback</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai encoder feedback") dan subbab berikutnya ("Sintesis sementara mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada encoder feedback rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam encoder feedback. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kendali skalar menjaga rasio V/f tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai encoder feedback dalam encoder feedback</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam encoder feedback. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal encoder feedback untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi pompa dan fan". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme di balik aplikasi pompa dan fan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi pompa dan fan; Penerapan aplikasi pompa dan fan pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi pompa dan fan; Salah tafsir yang lazim mengenai aplikasi pompa dan fan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi pompa dan fan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian mekanisme di balik aplikasi pompa dan fan. Pada akhir subbab, pembaca sanggup membedakan aplikasi pompa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi pompa dan fan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi pompa dan fan</li>
    <li>Pokok hubungan dasar aplikasi pompa pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi pompa dan fan, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — aplikasi pompa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi pompa dan fan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi pompa dan fan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi pompa dan fan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi pompa dan fan yang memuat aplikasi pompa: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada aplikasi pompa dan fan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi pompa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi pompa dan fan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi pompa dan fan. Ruang subbab berikutnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi pompa dan fan meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi pompa dan fan. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi pompa dan fan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi pompa dan fan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (vektor tanpa sensor mengestimasi keadaan motor dari model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi pompa dan fan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian mekanisme di balik aplikasi pompa dan fan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi pompa dalam mekanisme di balik aplikasi pompa dan fan</li>
    <li>Pokok fan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi pompa dan fan dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi pompa dan fan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi pompa dan fan bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi pompa dan fan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi pompa dan fan diambil kasus yang memuat aplikasi pompa, lalu aplikasi pompa dan fan dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi pompa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi pompa dan fan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi pompa dan fan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi pompa dan fan") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi pompa dan fan dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi pompa dan fan, kekeliruan khas pembaca adalah tertukar antara aplikasi pompa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian mekanisme di balik aplikasi pompa dan fan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi pompa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aplikasi pompa dan fan</li>
    <li>Pokok kegagalan model aplikasi pompa pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi pompa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi pompa dan fan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi pompa dan fan. Ruang subbab sebelumnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi pompa dan fan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian mekanisme di balik aplikasi pompa dan fan. Pada akhir subbab, pembaca sanggup membedakan aplikasi pompa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi pompa dan fan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi pompa dalam mekanisme di balik aplikasi pompa dan fan</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi pompa dan fan dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi pompa dan fan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi pompa dan fan bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi pompa dan fan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi pompa dan fan diambil kasus yang memuat aplikasi pompa, lalu aplikasi pompa dan fan dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi pompa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi pompa dan fan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi pompa dan fan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi pompa dan fan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi pompa dan fan dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi pompa dan fan, kekeliruan khas pembaca adalah tertukar antara aplikasi pompa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian mekanisme di balik aplikasi pompa dan fan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi pompa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi pompa dalam mekanisme di balik aplikasi pompa dan fan</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi pompa dan fan dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi pompa dan fan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi pompa dan fan bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi pompa dan fan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi pompa dan fan diambil kasus yang memuat aplikasi pompa, lalu aplikasi pompa dan fan dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi pompa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi pompa dan fan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi pompa dan fan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi pompa dan fan") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi pompa dan fan dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian mekanisme di balik aplikasi pompa dan fan. Pada akhir subbab, pembaca sanggup membedakan aplikasi pompa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi pompa dan fan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi pompa dalam mekanisme di balik aplikasi pompa dan fan</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi pompa dan fan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi pompa dan fan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi pompa dan fan untuk dipakai pada bab berikutnya, "Bukti dan data mengenai PID control". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Bukti dan data mengenai PID control</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian PID control dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PID control; Mekanisme PID control langkah demi langkah; Bukti, data, dan contoh pendukung PID control. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai PID control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID control dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian bukti dan data mengenai PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID control dalam bukti dan data mengenai PID control</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID control meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai PID control. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian bukti dan data mengenai PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai PID control</li>
    <li>Pokok hubungan dasar PID control pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID control sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — PID control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai PID control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID control diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID control dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada PID control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PID control dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme PID control langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID control dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme PID control langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID control sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID control rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai PID control. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme PID control langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian bukti dan data mengenai PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PID control langkah demi langkah dalam bukti dan data mengenai PID control</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID control dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — PID control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai PID control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID control bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai PID control diambil kasus yang memuat PID control, lalu PID control dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PID control") dan subbab berikutnya ("Bukti, data, dan contoh pendukung PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai PID control dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID control, kekeliruan khas pembaca adalah tertukar antara PID control dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian bukti dan data mengenai PID control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai PID control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID control pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — PID control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai PID control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai PID control. Ruang subbab sebelumnya ("Mekanisme PID control langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PID control langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian bukti dan data mengenai PID control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai PID control</li>
    <li>Pokok kegagalan model PID control pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID control") dan subbab berikutnya ("Pertanyaan terbuka terkait PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian bukti dan data mengenai PID control. Pada akhir subbab, pembaca sanggup membedakan PID control dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai PID control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PID control dalam bukti dan data mengenai PID control</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID control dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID control bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai PID control diambil kasus yang memuat PID control, lalu PID control dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PID control") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai PID control dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian bukti dan data mengenai PID control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PID control dalam bukti dan data mengenai PID control</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID control dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — PID control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai PID control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID control bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai PID control diambil kasus yang memuat PID control, lalu PID control dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai PID control untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami PID control". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai PID control dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID control, kekeliruan khas pembaca adalah tertukar antara PID control dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan pendekatan dalam memahami PID control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian PID control dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PID control; Mekanisme PID control langkah demi langkah; Bukti, data, dan contoh pendukung PID control. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami PID control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID control dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID control dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — PID control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID control meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami PID control. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Pada akhir subbab, pembaca sanggup membedakan PID control dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami PID control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Pokok hubungan dasar PID control pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — PID control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem kendali skalar menjaga rasio V/f tetap diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PID control dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme PID control langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID control dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme PID control langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID control ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (vektor tanpa sensor mengestimasi keadaan motor dari model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme PID control langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PID control langkah demi langkah dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID control sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — PID control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID control diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID control dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada PID control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PID control") dan subbab berikutnya ("Bukti, data, dan contoh pendukung PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID control sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID control rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami PID control. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID control pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — PID control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme PID control langkah demi langkah") dan subbab berikutnya ("Penerapan PID control pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PID control langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PID control pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan PID control pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Pada akhir subbab, pembaca sanggup membedakan PID control dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami PID control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PID control pada kasus nyata dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — PID control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID control") dan subbab berikutnya ("Pertanyaan terbuka terkait PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID control ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (soft starter membatasi arus dan torsi saat start); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PID control dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID control sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID control diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID control dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada PID control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PID control. Ruang subbab sebelumnya ("Penerapan PID control pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PID control pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID control sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID control dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PID control dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID control sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — PID control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID control diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID control dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada PID control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID control. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami PID control untuk dipakai pada bab berikutnya, "Keterkaitan harmonic filter dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID control sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID control rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami PID control. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keterkaitan harmonic filter dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian harmonic filter dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung harmonic filter; Penerapan harmonic filter pada kasus nyata; Pertanyaan terbuka terkait harmonic filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan harmonic filter dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian harmonic filter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian harmonic filter dalam keterkaitan harmonic filter dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — harmonic filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan harmonic filter dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan harmonic filter dengan bahasan lain di buku ini diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan harmonic filter dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic filter meletakkan bekal bagi seluruh rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan harmonic filter dengan bahasan lain di buku ini dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan harmonic filter dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic filter pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan harmonic filter dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan harmonic filter dengan bahasan lain di buku ini diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan harmonic filter dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian harmonic filter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan harmonic filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian harmonic filter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan harmonic filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan harmonic filter dengan bahasan lain di buku ini dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan harmonic filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic filter pada kasus nyata dalam keterkaitan harmonic filter dengan bahasan lain di buku ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan harmonic filter dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan harmonic filter dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic filter") dan subbab berikutnya ("Pertanyaan terbuka terkait harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan harmonic filter dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor loop tertutup: akurasi torsi di atas 95%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan harmonic filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan harmonic filter dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait harmonic filter dalam keterkaitan harmonic filter dengan bahasan lain di buku ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — harmonic filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan harmonic filter dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan harmonic filter dengan bahasan lain di buku ini diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan harmonic filter dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan harmonic filter pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan harmonic filter dengan bahasan lain di buku ini dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan harmonic filter dalam keterkaitan harmonic filter dengan bahasan lain di buku ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (harmonic filter) diurai lebih dulu, sebab kekeliruan pada keterkaitan harmonic filter dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan harmonic filter dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait harmonic filter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan harmonic filter dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem soft starter membatasi arus dan torsi saat start, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam harmonic filter dalam keterkaitan harmonic filter dengan bahasan lain di buku ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (harmonic filter) diurai lebih dulu, sebab kekeliruan pada keterkaitan harmonic filter dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan harmonic filter dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan harmonic filter") dan subbab berikutnya ("Sintesis sementara mengenai harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian keterkaitan harmonic filter dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai harmonic filter dalam keterkaitan harmonic filter dengan bahasan lain di buku ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan harmonic filter dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan harmonic filter dengan bahasan lain di buku ini diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan harmonic filter dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan harmonic filter dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Mekanisme di balik VFD block diagram (rectifier-DC link-inverter)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan harmonic filter dengan bahasan lain di buku ini dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Mekanisme di balik VFD block diagram (rectifier-DC link-inverter)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter); Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah; Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik VFD block diagram (rectifier-DC link-inverter) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil VFD block diagram (rectifier-DC link-inverter) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian VFD block diagram (rectifier-DC link-inverter) dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik VFD block diagram (rectifier-DC link-inverter) diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, VFD block diagram (rectifier-DC link-inverter) meletakkan bekal bagi seluruh rangkaian mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik VFD block diagram (rectifier-DC link-inverter) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok hubungan dasar VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — VFD block diagram (rectifier-DC link-inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik VFD block diagram (rectifier-DC link-inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik VFD block diagram (rectifier-DC link-inverter) diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik VFD block diagram (rectifier-DC link-inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian VFD block diagram (rectifier-DC link-inverter) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik VFD block diagram (rectifier-DC link-inverter) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada VFD block diagram (rectifier-DC link-inverter), kekeliruan khas pembaca adalah tertukar antara VFD block diagram (rectifier-DC link-inverter) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti VFD block diagram (rectifier-DC link-inverter) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — VFD block diagram (rectifier-DC link-inverter) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur VFD block diagram (rectifier-DC link-inverter) diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi VFD block diagram (rectifier-DC link-inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus VFD block diagram (rectifier-DC link-inverter) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada VFD block diagram (rectifier-DC link-inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data VFD block diagram (rectifier-DC link-inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang VFD block diagram (rectifier-DC link-inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik VFD block diagram (rectifier-DC link-inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil VFD block diagram (rectifier-DC link-inverter) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada VFD block diagram (rectifier-DC link-inverter) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kendali skalar menjaga rasio V/f tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Pada akhir subbab, pembaca sanggup membedakan VFD block diagram (rectifier-DC link-inverter) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — VFD block diagram (rectifier-DC link-inverter) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik VFD block diagram (rectifier-DC link-inverter) yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik VFD block diagram (rectifier-DC link-inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter) dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik VFD block diagram (rectifier-DC link-inverter) yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter) dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti VFD block diagram (rectifier-DC link-inverter) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — VFD block diagram (rectifier-DC link-inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik VFD block diagram (rectifier-DC link-inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur VFD block diagram (rectifier-DC link-inverter) diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi VFD block diagram (rectifier-DC link-inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus VFD block diagram (rectifier-DC link-inverter) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada VFD block diagram (rectifier-DC link-inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data VFD block diagram (rectifier-DC link-inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang VFD block diagram (rectifier-DC link-inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik VFD block diagram (rectifier-DC link-inverter) untuk dipakai pada bab berikutnya, "Keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil VFD block diagram (rectifier-DC link-inverter) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter); Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata; Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter); Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, VFD block diagram (rectifier-DC link-inverter) meletakkan bekal bagi seluruh rangkaian keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada VFD block diagram (rectifier-DC link-inverter) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (soft starter membatasi arus dan torsi saat start); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil VFD block diagram (rectifier-DC link-inverter) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada VFD block diagram (rectifier-DC link-inverter), kekeliruan khas pembaca adalah tertukar antara VFD block diagram (rectifier-DC link-inverter) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter) dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti VFD block diagram (rectifier-DC link-inverter) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — VFD block diagram (rectifier-DC link-inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur VFD block diagram (rectifier-DC link-inverter) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi VFD block diagram (rectifier-DC link-inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus VFD block diagram (rectifier-DC link-inverter) dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada VFD block diagram (rectifier-DC link-inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data VFD block diagram (rectifier-DC link-inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang VFD block diagram (rectifier-DC link-inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil VFD block diagram (rectifier-DC link-inverter) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada VFD block diagram (rectifier-DC link-inverter) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter) dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — VFD block diagram (rectifier-DC link-inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan VFD block diagram (rectifier-DC link-inverter) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai VFD block diagram (rectifier-DC link-inverter) dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti VFD block diagram (rectifier-DC link-inverter) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — VFD block diagram (rectifier-DC link-inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur VFD block diagram (rectifier-DC link-inverter) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi VFD block diagram (rectifier-DC link-inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus VFD block diagram (rectifier-DC link-inverter) dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada VFD block diagram (rectifier-DC link-inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data VFD block diagram (rectifier-DC link-inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang VFD block diagram (rectifier-DC link-inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan VFD block diagram (rectifier-DC link-inverter) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Model teoretis untuk encoder feedback". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil VFD block diagram (rectifier-DC link-inverter) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk encoder feedback</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian encoder feedback dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar encoder feedback; Mekanisme encoder feedback langkah demi langkah; Batas keabsahan dan kegagalan model encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk encoder feedback sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian encoder feedback dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian model teoretis untuk encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian encoder feedback dalam model teoretis untuk encoder feedback</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk encoder feedback. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian model teoretis untuk encoder feedback. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian model teoretis untuk encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk encoder feedback</li>
    <li>Pokok hubungan dasar encoder feedback pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk encoder feedback. Ruang subbab sebelumnya ("Pengertian encoder feedback dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme encoder feedback langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian encoder feedback dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme encoder feedback langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada encoder feedback rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk encoder feedback. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kendali skalar menjaga rasio V/f tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme encoder feedback langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian model teoretis untuk encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme encoder feedback langkah demi langkah dalam model teoretis untuk encoder feedback</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk encoder feedback. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar encoder feedback") dan subbab berikutnya ("Batas keabsahan dan kegagalan model encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk encoder feedback dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian model teoretis untuk encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk encoder feedback</li>
    <li>Pokok kegagalan model encoder feedback pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk encoder feedback. Ruang subbab sebelumnya ("Mekanisme encoder feedback langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme encoder feedback langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian model teoretis untuk encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait encoder feedback dalam model teoretis untuk encoder feedback</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model encoder feedback") dan subbab berikutnya ("Sintesis sementara mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk encoder feedback dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian model teoretis untuk encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai encoder feedback dalam model teoretis untuk encoder feedback</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem kendali skalar menjaga rasio V/f tetap diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk encoder feedback. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk encoder feedback untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi pompa dan fan; Mekanisme aplikasi pompa dan fan langkah demi langkah; Penerapan aplikasi pompa dan fan pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi pompa dan fan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Pada akhir subbab, pembaca sanggup membedakan aplikasi pompa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan</li>
    <li>Pokok hubungan dasar aplikasi pompa pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi pompa dan fan, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — aplikasi pompa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi pompa dan fan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi pompa dan fan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan yang memuat aplikasi pompa: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada aplikasi pompa dan fan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi pompa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi pompa dan fan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi pompa dan fan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi pompa dan fan meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi pompa dan fan langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi pompa dan fan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kendali skalar menjaga rasio V/f tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi pompa dan fan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi pompa dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan</li>
    <li>Pokok fan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi pompa dan fan, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — aplikasi pompa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi pompa dan fan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi pompa dan fan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan yang memuat aplikasi pompa: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada aplikasi pompa dan fan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi pompa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi pompa dan fan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi pompa dan fan") dan subbab berikutnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi pompa dan fan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi pompa dan fan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kendali skalar menjaga rasio V/f tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi pompa dan fan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi pompa dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan</li>
    <li>Pokok fan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Ruang subbab sebelumnya ("Mekanisme aplikasi pompa dan fan langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi pompa dan fan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi pompa dan fan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan</li>
    <li>Pokok kegagalan model aplikasi pompa pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — aplikasi pompa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Ruang subbab sebelumnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi pompa dan fan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Pada akhir subbab, pembaca sanggup membedakan aplikasi pompa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi pompa dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi pompa dan fan dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — aplikasi pompa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi pompa dan fan bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi pompa dan fan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan diambil kasus yang memuat aplikasi pompa, lalu aplikasi pompa dan fan dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi pompa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi pompa dan fan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi pompa dan fan". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi pompa dan fan dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pertanyaan terbuka seputar aplikasi pompa dan fan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi pompa dan fan; Penerapan aplikasi pompa dan fan pada kasus nyata; Pertanyaan terbuka terkait aplikasi pompa dan fan; Sejarah singkat pemahaman tentang aplikasi pompa dan fan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi pompa dan fan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi pompa dan fan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi pompa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar aplikasi pompa dan fan</li>
    <li>Pokok hubungan dasar aplikasi pompa pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi pompa dan fan sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — aplikasi pompa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi pompa dan fan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi pompa dan fan diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi pompa dan fan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi pompa dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada aplikasi pompa dan fan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi pompa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi pompa dan fan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi pompa dan fan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi pompa dan fan meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi pompa dan fan. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi pompa dan fan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi pompa dan fan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi pompa dan fan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi pompa dan fan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi pompa dan fan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi pompa dan fan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi pompa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi pompa dalam pertanyaan terbuka seputar aplikasi pompa dan fan</li>
    <li>Pokok fan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi pompa dan fan, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi pompa dan fan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi pompa dan fan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi pompa dan fan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi pompa dan fan yang memuat aplikasi pompa: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada aplikasi pompa dan fan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi pompa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi pompa dan fan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi pompa dan fan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi pompa dan fan") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi pompa dan fan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (soft starter membatasi arus dan torsi saat start); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi pompa dan fan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi pompa dalam pertanyaan terbuka seputar aplikasi pompa dan fan</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi pompa dan fan dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (aplikasi pompa) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi pompa dan fan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi pompa dan fan bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi pompa dan fan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi pompa dan fan diambil kasus yang memuat aplikasi pompa, lalu aplikasi pompa dan fan dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi pompa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi pompa dan fan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi pompa dan fan. Ruang subbab sebelumnya ("Penerapan aplikasi pompa dan fan pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi pompa dan fan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi pompa dan fan dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi pompa dan fan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi pompa dalam pertanyaan terbuka seputar aplikasi pompa dan fan</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi pompa dan fan, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — aplikasi pompa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi pompa dan fan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi pompa dan fan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi pompa dan fan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi pompa dan fan yang memuat aplikasi pompa: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada aplikasi pompa dan fan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi pompa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi pompa dan fan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi pompa dan fan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi pompa dan fan") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi pompa dan fan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi pompa dan fan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi pompa dan fan secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi pompa dan fan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi pompa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi pompa dalam pertanyaan terbuka seputar aplikasi pompa dan fan</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi pompa dan fan, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — aplikasi pompa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi pompa dan fan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi pompa dan fan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi pompa dan fan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi pompa dan fan yang memuat aplikasi pompa: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada aplikasi pompa dan fan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi pompa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi pompa dan fan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi pompa dan fan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi pompa dan fan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi pompa dan fan" sebagai bekal masuk; tanpa bekal itu, aplikasi pompa dan fan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi pompa dan fan untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar harmonic filter". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pertanyaan terbuka seputar harmonic filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian harmonic filter dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar harmonic filter; Penerapan harmonic filter pada kasus nyata; Batas keabsahan dan kegagalan model harmonic filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar harmonic filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian harmonic filter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian pertanyaan terbuka seputar harmonic filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian harmonic filter dalam pertanyaan terbuka seputar harmonic filter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — harmonic filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar harmonic filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar harmonic filter diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar harmonic filter dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic filter meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar harmonic filter. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar harmonic filter dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian pertanyaan terbuka seputar harmonic filter. Pada akhir subbab, pembaca sanggup membedakan harmonic filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar harmonic filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar harmonic filter</li>
    <li>Pokok hubungan dasar harmonic filter pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic filter sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar harmonic filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic filter diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic filter dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada harmonic filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar harmonic filter. Ruang subbab sebelumnya ("Pengertian harmonic filter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan harmonic filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian harmonic filter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan harmonic filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar harmonic filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan harmonic filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian pertanyaan terbuka seputar harmonic filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic filter pada kasus nyata dalam pertanyaan terbuka seputar harmonic filter</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — harmonic filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar harmonic filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar harmonic filter diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar harmonic filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar harmonic filter") dan subbab berikutnya ("Batas keabsahan dan kegagalan model harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar harmonic filter dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic filter, kekeliruan khas pembaca adalah tertukar antara harmonic filter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian pertanyaan terbuka seputar harmonic filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar harmonic filter</li>
    <li>Pokok kegagalan model harmonic filter pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (harmonic filter) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar harmonic filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar harmonic filter diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar harmonic filter. Ruang subbab sebelumnya ("Penerapan harmonic filter pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar harmonic filter dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian pertanyaan terbuka seputar harmonic filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic filter dalam pertanyaan terbuka seputar harmonic filter</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic filter, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (harmonic filter) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar harmonic filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar harmonic filter yang memuat harmonic filter: diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada harmonic filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar harmonic filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model harmonic filter") dan subbab berikutnya ("Sintesis sementara mengenai harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai harmonic filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai harmonic filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic filter secara tepat dalam rangkaian pertanyaan terbuka seputar harmonic filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai harmonic filter dalam pertanyaan terbuka seputar harmonic filter</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic filter dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — harmonic filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar harmonic filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic filter bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar harmonic filter diambil kasus yang memuat harmonic filter, lalu harmonic filter dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar harmonic filter. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang harmonic filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang harmonic filter" sebagai bekal masuk; tanpa bekal itu, harmonic filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar harmonic filter untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar harmonic filter dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah; Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata; Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter); Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai VFD block diagram (rectifier-DC link-inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti VFD block diagram (rectifier-DC link-inverter) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur VFD block diagram (rectifier-DC link-inverter) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi VFD block diagram (rectifier-DC link-inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus VFD block diagram (rectifier-DC link-inverter) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada VFD block diagram (rectifier-DC link-inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data VFD block diagram (rectifier-DC link-inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang VFD block diagram (rectifier-DC link-inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Ruang subbab berikutnya ("Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, VFD block diagram (rectifier-DC link-inverter) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Ke depan, hasilnya diteruskan ke "Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil VFD block diagram (rectifier-DC link-inverter) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada VFD block diagram (rectifier-DC link-inverter) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil VFD block diagram (rectifier-DC link-inverter) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme VFD block diagram (rectifier-DC link-inverter) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada VFD block diagram (rectifier-DC link-inverter), kekeliruan khas pembaca adalah tertukar antara VFD block diagram (rectifier-DC link-inverter) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Pada akhir subbab, pembaca sanggup membedakan VFD block diagram (rectifier-DC link-inverter) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Pokok kegagalan model VFD block diagram (rectifier-DC link-inverter) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan VFD block diagram (rectifier-DC link-inverter) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai VFD block diagram (rectifier-DC link-inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter) dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti VFD block diagram (rectifier-DC link-inverter) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur VFD block diagram (rectifier-DC link-inverter) diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi VFD block diagram (rectifier-DC link-inverter) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus VFD block diagram (rectifier-DC link-inverter) dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada VFD block diagram (rectifier-DC link-inverter), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data VFD block diagram (rectifier-DC link-inverter) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang VFD block diagram (rectifier-DC link-inverter) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil VFD block diagram (rectifier-DC link-inverter) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada VFD block diagram (rectifier-DC link-inverter) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kendali skalar menjaga rasio V/f tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai VFD block diagram (rectifier-DC link-inverter) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter) dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — VFD block diagram (rectifier-DC link-inverter) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok VFD block diagram (rectifier-DC link-inverter) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter) dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah VFD block diagram (rectifier-DC link-inverter), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — VFD block diagram (rectifier-DC link-inverter) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks VFD block diagram (rectifier-DC link-inverter).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) yang memuat VFD block diagram (rectifier-DC link-inverter): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada VFD block diagram (rectifier-DC link-inverter) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada VFD block diagram (rectifier-DC link-inverter) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada VFD block diagram (rectifier-DC link-inverter), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan VFD block diagram (rectifier-DC link-inverter) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter). Pada akhir subbab, pembaca sanggup membedakan VFD block diagram (rectifier-DC link-inverter) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam VFD block diagram (rectifier-DC link-inverter) dalam parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: VFD block diagram (rectifier-DC link-inverter) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (VFD block diagram (rectifier-DC link-inverter)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada VFD block diagram (rectifier-DC link-inverter) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal VFD block diagram (rectifier-DC link-inverter) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) diambil kasus yang memuat VFD block diagram (rectifier-DC link-inverter), lalu VFD block diagram (rectifier-DC link-inverter) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data VFD block diagram (rectifier-DC link-inverter) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga VFD block diagram (rectifier-DC link-inverter) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang VFD block diagram (rectifier-DC link-inverter)" sebagai bekal masuk; tanpa bekal itu, VFD block diagram (rectifier-DC link-inverter) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada VFD block diagram (rectifier-DC link-inverter) dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VFD (Variable Frequency Drive) untuk Motor AC" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: VFD (Variable Frequency Drive) untuk Motor AC. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Penggerak Elektrik dan Kontrol Motor. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
