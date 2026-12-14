<h1>Class Imbalance: SMOTE dan Class Weight</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Class imbalance (SMOTE, ADASYN; class weight; undersampling; metrics: F1, PR-AUC); aplikasi (fraud detection, disease detection); aplikasi di industri (fintech, kesehatan). TIDAK membahas ensemble (dibahas di Buku 10)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: class Imbalance: SMOTE dan Class Weight untuk dipakai pada bab berikutnya, "Metrics: F1, PR-AUC)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Metrics: F1, PR-AUC)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: F1, PR-AUC); Bukti, data, dan contoh pendukung metrics: F1, PR-AUC); Batas keabsahan dan kegagalan model metrics: F1, PR-AUC); Salah tafsir yang lazim mengenai metrics: F1, PR-AUC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan metrics: F1, PR-AUC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian metrics: F1, PR-AUC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: F1 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam metrics: F1, PR-AUC)</li>
    <li>Pokok hubungan dasar metrics: F1 pada subbab ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — metrics: F1; PR-AUC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metrics: F1, PR-AUC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: F1, PR-AUC) meletakkan bekal bagi seluruh rangkaian metrics: F1, PR-AUC). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: F1, PR-AUC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai K optimal dipilih lewat validasi silang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam metrics: F1, PR-AUC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: F1 pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — metrics: F1; PR-AUC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metrics: F1, PR-AUC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam metrics: F1, PR-AUC)</li>
    <li>Pokok kegagalan model metrics: F1 pada subbab ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — metrics: F1; PR-AUC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metrics: F1, PR-AUC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metrics: F1 dalam metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: F1, PR-AUC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SVM efektif pada ruang berdimensi tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: F1 dalam metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metrics: F1, PR-AUC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: F1 dalam metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — metrics: F1; PR-AUC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metrics: F1, PR-AUC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: F1, PR-AUC)") dan subbab berikutnya ("Sintesis sementara mengenai metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: F1 dalam metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — metrics: F1; PR-AUC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metrics: F1, PR-AUC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal metrics: F1, PR-AUC) untuk dipakai pada bab berikutnya, "Keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan metrics: F1, PR-AUC) dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: F1, PR-AUC); Bukti, data, dan contoh pendukung metrics: F1, PR-AUC); Penerapan metrics: F1, PR-AUC) pada kasus nyata; Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar metrics: F1 pada subbab ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: F1, PR-AUC) meletakkan bekal bagi seluruh rangkaian keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: F1, PR-AUC), kekeliruan khas pembaca adalah tertukar antara metrics: F1 dan PR-AUC), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: F1 pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)") dan subbab berikutnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metrics: F1, PR-AUC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan metrics: F1, PR-AUC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: F1 dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini</li>
    <li>Pokok PR-AUC) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metrics: F1, PR-AUC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: F1 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: F1 dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — metrics: F1; PR-AUC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metrics: F1, PR-AUC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan metrics: F1 dari PR-AUC) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: F1 dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan metrics: F1, PR-AUC) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada undersampling". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada undersampling</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme undersampling langkah demi langkah; Bukti, data, dan contoh pendukung undersampling; Penerapan undersampling pada kasus nyata; Teknik pengukuran yang terkait dengan undersampling. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada undersampling sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme undersampling langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada undersampling. Pada akhir subbab, pembaca sanggup membedakan undersampling dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada undersampling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme undersampling langkah demi langkah dalam parameter penentu dan sensitivitasnya pada undersampling</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (undersampling) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada undersampling umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, undersampling meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada undersampling. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada undersampling ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada undersampling. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok undersampling tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada undersampling</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung undersampling pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada undersampling. Ruang subbab sebelumnya ("Mekanisme undersampling langkah demi langkah") dan subbab berikutnya ("Penerapan undersampling pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme undersampling langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan undersampling pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan undersampling pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada undersampling. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil undersampling dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan undersampling pada kasus nyata dalam parameter penentu dan sensitivitasnya pada undersampling</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (undersampling) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada undersampling umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung undersampling") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada undersampling ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (XGBoost dan LightGBM unggul di kompetisi data); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada undersampling. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai undersampling — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan undersampling dalam parameter penentu dan sensitivitasnya pada undersampling</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada undersampling. Ruang subbab sebelumnya ("Penerapan undersampling pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan undersampling pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada undersampling ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada undersampling. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil undersampling dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam undersampling dalam parameter penentu dan sensitivitasnya pada undersampling</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada undersampling. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan undersampling") dan subbab berikutnya ("Sintesis sementara mengenai undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada undersampling. Pada akhir subbab, pembaca sanggup membedakan undersampling dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada undersampling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai undersampling dalam parameter penentu dan sensitivitasnya pada undersampling</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: undersampling dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada undersampling bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal undersampling dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada undersampling diambil kasus yang memuat undersampling, lalu undersampling dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data undersampling dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga undersampling harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada undersampling untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada undersampling dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan); Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (fintech dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (aplikasi di industri (fintech; kesehatan)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (fintech, kesehatan) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (fintech — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (fintech dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (fintech, kesehatan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (fintech pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (fintech, kesehatan), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (fintech, kesehatan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) yang memuat aplikasi di industri (fintech: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi di industri (fintech, kesehatan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (fintech diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kegagalan model aplikasi di industri (fintech pada subbab ini</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (aplikasi di industri (fintech; kesehatan)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (fintech — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (fintech dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (fintech dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (fintech dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) untuk dipakai pada bab berikutnya, "Undersampling". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi di industri (fintech, kesehatan) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (fintech, kesehatan), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (fintech dan kesehatan), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Undersampling</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar undersampling; Bukti, data, dan contoh pendukung undersampling; Penerapan undersampling pada kasus nyata; Salah tafsir yang lazim mengenai undersampling. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan undersampling sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian undersampling. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok undersampling tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam undersampling</li>
    <li>Pokok hubungan dasar undersampling pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti undersampling sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (undersampling) diurai lebih dulu, sebab kekeliruan pada undersampling umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur undersampling diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi undersampling pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus undersampling dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada undersampling, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data undersampling yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang undersampling dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, undersampling meletakkan bekal bagi seluruh rangkaian undersampling. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil undersampling sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada undersampling rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam undersampling. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian undersampling. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok undersampling tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam undersampling</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung undersampling pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti undersampling sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (undersampling) diurai lebih dulu, sebab kekeliruan pada undersampling umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur undersampling diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi undersampling pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus undersampling dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada undersampling, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data undersampling yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang undersampling dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam undersampling. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar undersampling") dan subbab berikutnya ("Penerapan undersampling pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan undersampling pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil undersampling sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan undersampling pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian undersampling. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai undersampling — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan undersampling pada kasus nyata dalam undersampling</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: undersampling dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada undersampling bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal undersampling dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi undersampling diambil kasus yang memuat undersampling, lalu undersampling dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data undersampling dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga undersampling harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam undersampling. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung undersampling") dan subbab berikutnya ("Salah tafsir yang lazim mengenai undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan undersampling dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada undersampling, kekeliruan khas pembaca adalah tertukar antara undersampling dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian undersampling. Pada akhir subbab, pembaca sanggup membedakan undersampling dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam undersampling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai undersampling dalam undersampling</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti undersampling sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — undersampling — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di undersampling, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur undersampling diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi undersampling pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus undersampling dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada undersampling, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data undersampling yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang undersampling dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam undersampling. Ruang subbab sebelumnya ("Penerapan undersampling pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan undersampling pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil undersampling sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada undersampling rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam undersampling. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian undersampling. Pada akhir subbab, pembaca sanggup membedakan undersampling dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam undersampling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait undersampling dalam undersampling</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam undersampling. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai undersampling") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian undersampling. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai undersampling — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan undersampling dalam undersampling</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: undersampling dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (undersampling) diurai lebih dulu, sebab kekeliruan pada undersampling umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada undersampling bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal undersampling dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi undersampling diambil kasus yang memuat undersampling, lalu undersampling dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data undersampling dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga undersampling harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait undersampling") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan undersampling dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada undersampling, kekeliruan khas pembaca adalah tertukar antara undersampling dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian undersampling. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil undersampling dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam undersampling dalam undersampling</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti undersampling sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — undersampling — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di undersampling, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur undersampling diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi undersampling pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus undersampling dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada undersampling, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data undersampling yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang undersampling dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal undersampling untuk dipakai pada bab berikutnya, "Aplikasi di industri (fintech, kesehatan)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil undersampling sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Aplikasi di industri (fintech, kesehatan)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan); Salah tafsir yang lazim mengenai aplikasi di industri (fintech, kesehatan); Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di industri (fintech, kesehatan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (fintech dalam aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri (fintech, kesehatan). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (fintech, kesehatan) meletakkan bekal bagi seluruh rangkaian aplikasi di industri (fintech, kesehatan). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri (fintech, kesehatan) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok hubungan dasar aplikasi di industri (fintech pada subbab ini</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (fintech, kesehatan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri (fintech, kesehatan) dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (fintech, kesehatan), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (fintech dan kesehatan), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian aplikasi di industri (fintech, kesehatan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (fintech — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (fintech dalam aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (fintech, kesehatan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi di industri (fintech, kesehatan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech dalam aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian aplikasi di industri (fintech, kesehatan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (fintech — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (fintech dalam aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (fintech, kesehatan), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (fintech, kesehatan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (fintech, kesehatan) yang memuat aplikasi di industri (fintech: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada aplikasi di industri (fintech, kesehatan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (fintech diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi di industri (fintech, kesehatan) untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di industri (fintech, kesehatan)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk aplikasi di industri (fintech, kesehatan)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan); Penerapan aplikasi di industri (fintech, kesehatan) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan); Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri (fintech, kesehatan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (fintech pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (fintech, kesehatan), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (fintech, kesehatan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri (fintech, kesehatan) yang memuat aplikasi di industri (fintech: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada aplikasi di industri (fintech, kesehatan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (fintech diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri (fintech, kesehatan). Ruang subbab berikutnya ("Penerapan aplikasi di industri (fintech, kesehatan) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (fintech, kesehatan) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di industri (fintech, kesehatan). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri (fintech, kesehatan) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri (fintech, kesehatan) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (fintech, kesehatan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (fintech dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (fintech dalam model teoretis untuk aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (fintech, kesehatan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kegagalan model aplikasi di industri (fintech pada subbab ini</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri (fintech, kesehatan) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri (fintech, kesehatan) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (fintech, kesehatan) dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (fintech dalam model teoretis untuk aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (aplikasi di industri (fintech; kesehatan)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri (fintech, kesehatan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (fintech, kesehatan) dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (fintech dalam model teoretis untuk aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (aplikasi di industri (fintech; kesehatan)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri (fintech, kesehatan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (fintech, kesehatan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (fintech, kesehatan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (fintech dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (fintech dalam model teoretis untuk aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (fintech, kesehatan), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (fintech, kesehatan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri (fintech, kesehatan) yang memuat aplikasi di industri (fintech: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada aplikasi di industri (fintech, kesehatan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (fintech diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di industri (fintech, kesehatan) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang class weight". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sejarah perkembangan pemahaman tentang class weight</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian class weight dan kedudukannya dalam bab ini; Mekanisme class weight langkah demi langkah; Penerapan class weight pada kasus nyata; Pertanyaan terbuka terkait class weight. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang class weight sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian class weight dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan class weight secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang class weight. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai class weight — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian class weight dalam sejarah perkembangan pemahaman tentang class weight</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah class weight, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (class weight) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang class weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks class weight.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada class weight, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang class weight yang memuat class weight: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada class weight baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada class weight diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada class weight, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang class weight. Ruang subbab berikutnya ("Mekanisme class weight langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, class weight meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang class weight. Ke depan, hasilnya diteruskan ke "Mekanisme class weight langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme class weight langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan class weight secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang class weight. Pada akhir subbab, pembaca sanggup membedakan class weight dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang class weight.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme class weight langkah demi langkah dalam sejarah perkembangan pemahaman tentang class weight</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: class weight dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (class weight) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang class weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada class weight bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal class weight dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang class weight diambil kasus yang memuat class weight, lalu class weight dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data class weight dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga class weight harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang class weight. Ruang subbab sebelumnya ("Pengertian class weight dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan class weight pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian class weight dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, class weight kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan class weight pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang class weight dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada class weight, kekeliruan khas pembaca adalah tertukar antara class weight dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan class weight pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan class weight secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang class weight. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil class weight dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan class weight pada kasus nyata dalam sejarah perkembangan pemahaman tentang class weight</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah class weight, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (class weight) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang class weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks class weight.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada class weight, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang class weight yang memuat class weight: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada class weight baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada class weight diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada class weight, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang class weight. Ruang subbab sebelumnya ("Mekanisme class weight langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait class weight") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme class weight langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, class weight kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait class weight", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada class weight ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait class weight</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan class weight secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang class weight. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil class weight dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait class weight dalam sejarah perkembangan pemahaman tentang class weight</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti class weight sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (class weight) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang class weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur class weight diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi class weight pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus class weight dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada class weight, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data class weight yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang class weight dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang class weight. Ruang subbab sebelumnya ("Penerapan class weight pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang class weight") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan class weight pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, class weight kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang class weight", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil class weight sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang class weight</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan class weight secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang class weight. Pada akhir subbab, pembaca sanggup membedakan class weight dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang class weight.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang class weight dalam sejarah perkembangan pemahaman tentang class weight</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: class weight dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — class weight — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang class weight, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada class weight bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal class weight dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang class weight diambil kasus yang memuat class weight, lalu class weight dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data class weight dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga class weight harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang class weight. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait class weight") dan subbab berikutnya ("Sintesis sementara mengenai class weight") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait class weight" sebagai bekal masuk; tanpa bekal itu, class weight kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai class weight", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang class weight dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai class weight</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan class weight secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang class weight. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai class weight — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai class weight dalam sejarah perkembangan pemahaman tentang class weight</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah class weight, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — class weight — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang class weight. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks class weight.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada class weight, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang class weight yang memuat class weight: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada class weight baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada class weight diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada class weight, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang class weight. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang class weight") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang class weight" sebagai bekal masuk; tanpa bekal itu, class weight kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang class weight untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang undersampling". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Salah tafsir yang lazim tentang undersampling</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar undersampling; Penerapan undersampling pada kasus nyata; Salah tafsir yang lazim mengenai undersampling; Sejarah singkat pemahaman tentang undersampling. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang undersampling sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian salah tafsir yang lazim tentang undersampling. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok undersampling tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang undersampling</li>
    <li>Pokok hubungan dasar undersampling pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti undersampling sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur undersampling diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi undersampling pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus undersampling dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada undersampling, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data undersampling yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang undersampling dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan undersampling pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, undersampling meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang undersampling. Ke depan, hasilnya diteruskan ke "Penerapan undersampling pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil undersampling sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada undersampling rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang undersampling. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai K optimal dipilih lewat validasi silang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan undersampling pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian salah tafsir yang lazim tentang undersampling. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai undersampling — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan undersampling pada kasus nyata dalam salah tafsir yang lazim tentang undersampling</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (undersampling) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang undersampling umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang undersampling. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar undersampling") dan subbab berikutnya ("Salah tafsir yang lazim mengenai undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada undersampling ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian salah tafsir yang lazim tentang undersampling. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok undersampling tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai undersampling dalam salah tafsir yang lazim tentang undersampling</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: undersampling dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada undersampling bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal undersampling dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang undersampling diambil kasus yang memuat undersampling, lalu undersampling dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data undersampling dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga undersampling harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang undersampling dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan undersampling pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan undersampling pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang undersampling dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada undersampling, kekeliruan khas pembaca adalah tertukar antara undersampling dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian salah tafsir yang lazim tentang undersampling. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok undersampling tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang undersampling dalam salah tafsir yang lazim tentang undersampling</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — undersampling — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang undersampling, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang undersampling. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai undersampling") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian salah tafsir yang lazim tentang undersampling. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok undersampling tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam undersampling dalam salah tafsir yang lazim tentang undersampling</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — undersampling — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang undersampling, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang undersampling. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang undersampling") dan subbab berikutnya ("Sintesis sementara mengenai undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai undersampling", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai undersampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan undersampling secara tepat dalam rangkaian salah tafsir yang lazim tentang undersampling. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai undersampling — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai undersampling dalam salah tafsir yang lazim tentang undersampling</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah undersampling, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — undersampling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang undersampling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks undersampling.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada undersampling, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang undersampling yang memuat undersampling: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada undersampling baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada undersampling diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada undersampling, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang undersampling. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam undersampling") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam undersampling" sebagai bekal masuk; tanpa bekal itu, undersampling kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang undersampling untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection); Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection); Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Pada akhir subbab, pembaca sanggup membedakan aplikasi (fraud detection dari disease detection) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)</li>
    <li>Pokok hubungan dasar aplikasi (fraud detection pada subbab ini</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (fraud detection, disease detection) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (fraud detection; disease detection) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (fraud detection, disease detection) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (fraud detection, disease detection) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) diambil kasus yang memuat aplikasi (fraud detection, lalu aplikasi (fraud detection, disease detection) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (fraud detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (fraud detection, disease detection) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Ruang subbab berikutnya ("Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (fraud detection, disease detection) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (fraud detection, disease detection), kekeliruan khas pembaca adalah tertukar antara aplikasi (fraud detection dan disease detection), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Pada akhir subbab, pembaca sanggup membedakan aplikasi (fraud detection dari disease detection) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (fraud detection dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (aplikasi (fraud detection; disease detection)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (fraud detection, disease detection) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Pada akhir subbab, pembaca sanggup membedakan aplikasi (fraud detection dari disease detection) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (fraud detection pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (fraud detection, disease detection) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (aplikasi (fraud detection; disease detection)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (fraud detection, disease detection) diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (fraud detection, disease detection) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (fraud detection dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada aplikasi (fraud detection, disease detection), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (fraud detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (fraud detection, disease detection) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (fraud detection, disease detection) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (fraud detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (fraud detection dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (fraud detection; disease detection) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (fraud detection, disease detection) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Pada akhir subbab, pembaca sanggup membedakan aplikasi (fraud detection dari disease detection) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)</li>
    <li>Pokok kegagalan model aplikasi (fraud detection pada subbab ini</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (fraud detection; disease detection) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (fraud detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (fraud detection dalam parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (fraud detection; disease detection) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi (fraud detection, disease detection) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (fraud detection, disease detection) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan); Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan); Sejarah singkat pemahaman tentang aplikasi di industri (fintech, kesehatan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok hubungan dasar aplikasi di industri (fintech pada subbab ini</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (fintech, kesehatan) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (fintech, kesehatan), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (fintech dan kesehatan), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (fintech dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (fintech, kesehatan), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (fintech dan kesehatan), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kegagalan model aplikasi di industri (fintech pada subbab ini</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (fintech, kesehatan), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (fintech, kesehatan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) yang memuat aplikasi di industri (fintech: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi di industri (fintech, kesehatan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (fintech diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri (fintech, kesehatan) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (fintech dari kesehatan) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (fintech dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (fintech, kesehatan), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (fintech, kesehatan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) yang memuat aplikasi di industri (fintech: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada aplikasi di industri (fintech, kesehatan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (fintech diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (fintech dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (fintech, kesehatan), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (fintech, kesehatan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) yang memuat aplikasi di industri (fintech: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada aplikasi di industri (fintech, kesehatan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (fintech diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (fintech, kesehatan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (fintech, kesehatan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SVM efektif pada ruang berdimensi tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (fintech dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (fintech, kesehatan) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (fintech; kesehatan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (fintech, kesehatan) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (fintech, kesehatan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) diambil kasus yang memuat aplikasi di industri (fintech, lalu aplikasi di industri (fintech, kesehatan) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (fintech dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (fintech, kesehatan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri (fintech, kesehatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (fintech, kesehatan) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (fintech tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (fintech dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan)</li>
    <li>Pokok kesehatan) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (fintech, kesehatan) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — aplikasi di industri (fintech; kesehatan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (fintech, kesehatan) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (fintech, kesehatan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (fintech dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada aplikasi di industri (fintech, kesehatan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (fintech yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (fintech, kesehatan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri (fintech, kesehatan)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (fintech, kesehatan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi di industri (fintech, kesehatan) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami metrics: F1, PR-AUC)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (fintech, kesehatan) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan pendekatan dalam memahami metrics: F1, PR-AUC)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: F1, PR-AUC); Bukti, data, dan contoh pendukung metrics: F1, PR-AUC); Penerapan metrics: F1, PR-AUC) pada kasus nyata; Batas keabsahan dan kegagalan model metrics: F1, PR-AUC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC)</li>
    <li>Pokok hubungan dasar metrics: F1 pada subbab ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: F1, PR-AUC) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: F1, PR-AUC), kekeliruan khas pembaca adalah tertukar antara metrics: F1 dan PR-AUC), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: F1 pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)") dan subbab berikutnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metrics: F1, PR-AUC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan metrics: F1, PR-AUC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: F1 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: F1 dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: F1, PR-AUC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: F1 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC)</li>
    <li>Pokok kegagalan model metrics: F1 pada subbab ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metrics: F1, PR-AUC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: F1 dalam perbandingan pendekatan dalam memahami metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) untuk dipakai pada bab berikutnya, "Mekanisme di balik metrics: F1, PR-AUC)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metrics: F1, PR-AUC) dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Mekanisme di balik metrics: F1, PR-AUC)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian metrics: F1, PR-AUC) dan kedudukannya dalam bab ini; Mekanisme metrics: F1, PR-AUC) langkah demi langkah; Bukti, data, dan contoh pendukung metrics: F1, PR-AUC); Penerapan metrics: F1, PR-AUC) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik metrics: F1, PR-AUC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metrics: F1, PR-AUC) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian mekanisme di balik metrics: F1, PR-AUC). Pada akhir subbab, pembaca sanggup membedakan metrics: F1 dari PR-AUC) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metrics: F1, PR-AUC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metrics: F1 dalam mekanisme di balik metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: F1, PR-AUC). Ruang subbab berikutnya ("Mekanisme metrics: F1, PR-AUC) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: F1, PR-AUC) meletakkan bekal bagi seluruh rangkaian mekanisme di balik metrics: F1, PR-AUC). Ke depan, hasilnya diteruskan ke "Mekanisme metrics: F1, PR-AUC) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metrics: F1, PR-AUC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian mekanisme di balik metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metrics: F1 dalam mekanisme di balik metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian metrics: F1, PR-AUC) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metrics: F1, PR-AUC) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metrics: F1, PR-AUC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik metrics: F1, PR-AUC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian mekanisme di balik metrics: F1, PR-AUC). Pada akhir subbab, pembaca sanggup membedakan metrics: F1 dari PR-AUC) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metrics: F1, PR-AUC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik metrics: F1, PR-AUC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: F1 pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Mekanisme metrics: F1, PR-AUC) langkah demi langkah") dan subbab berikutnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metrics: F1, PR-AUC) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metrics: F1, PR-AUC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan metrics: F1, PR-AUC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian mekanisme di balik metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: F1 dalam mekanisme di balik metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: F1, PR-AUC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian mekanisme di balik metrics: F1, PR-AUC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: F1 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: F1 dalam mekanisme di balik metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: F1; PR-AUC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metrics: F1, PR-AUC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metrics: F1, PR-AUC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian mekanisme di balik metrics: F1, PR-AUC). Pada akhir subbab, pembaca sanggup membedakan metrics: F1 dari PR-AUC) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metrics: F1, PR-AUC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: F1 dalam mekanisme di balik metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: F1, PR-AUC)") dan subbab berikutnya ("Sintesis sementara mengenai metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik metrics: F1, PR-AUC) dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian mekanisme di balik metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: F1 dalam mekanisme di balik metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik metrics: F1, PR-AUC) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi (fraud detection, disease detection)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Bukti dan data mengenai aplikasi (fraud detection, disease detection)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection); Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection); Salah tafsir yang lazim mengenai aplikasi (fraud detection, disease detection); Pertanyaan terbuka terkait aplikasi (fraud detection, disease detection). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (fraud detection, disease detection) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (fraud detection, disease detection). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (fraud detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi (fraud detection, disease detection)</li>
    <li>Pokok hubungan dasar aplikasi (fraud detection pada subbab ini</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (aplikasi (fraud detection; disease detection)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (fraud detection, disease detection) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (fraud detection, disease detection) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi (fraud detection, disease detection). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (fraud detection, disease detection) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (XGBoost dan LightGBM unggul di kompetisi data); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (fraud detection, disease detection). Pada akhir subbab, pembaca sanggup membedakan aplikasi (fraud detection dari disease detection) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi (fraud detection, disease detection)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (fraud detection pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (fraud detection, disease detection) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (fraud detection; disease detection) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (fraud detection, disease detection), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (fraud detection, disease detection) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (fraud detection, disease detection) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (fraud detection dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (fraud detection, disease detection), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (fraud detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (fraud detection, disease detection) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (fraud detection, disease detection) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (fraud detection, disease detection). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (fraud detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (fraud detection dalam bukti dan data mengenai aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (fraud detection, disease detection) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — aplikasi (fraud detection; disease detection) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (fraud detection, disease detection) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (fraud detection, disease detection) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (fraud detection dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada aplikasi (fraud detection, disease detection), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (fraud detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (fraud detection, disease detection) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (fraud detection, disease detection) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (fraud detection, disease detection) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (fraud detection, disease detection). Pada akhir subbab, pembaca sanggup membedakan aplikasi (fraud detection dari disease detection) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (fraud detection dalam bukti dan data mengenai aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — aplikasi (fraud detection; disease detection) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (fraud detection, disease detection)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (fraud detection, disease detection). Pada akhir subbab, pembaca sanggup membedakan aplikasi (fraud detection dari disease detection) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (fraud detection dalam bukti dan data mengenai aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (fraud detection, disease detection) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (aplikasi (fraud detection; disease detection)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (fraud detection, disease detection) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (fraud detection, disease detection) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (fraud detection, disease detection) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (fraud detection dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada aplikasi (fraud detection, disease detection), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (fraud detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (fraud detection, disease detection) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (fraud detection, disease detection)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (fraud detection, disease detection) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (fraud detection, disease detection). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (fraud detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (fraud detection dalam bukti dan data mengenai aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (fraud detection; disease detection) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (fraud detection, disease detection), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi (fraud detection, disease detection) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (fraud detection, disease detection) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection); Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah; Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (fraud detection, disease detection) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (fraud detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (fraud detection dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (fraud detection, disease detection) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (fraud detection; disease detection) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (fraud detection, disease detection), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (fraud detection, disease detection) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (fraud detection, disease detection) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) diambil kasus yang memuat aplikasi (fraud detection, lalu aplikasi (fraud detection, disease detection) dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (fraud detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (fraud detection, disease detection) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (fraud detection, disease detection) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (fraud detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)</li>
    <li>Pokok hubungan dasar aplikasi (fraud detection pada subbab ini</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (fraud detection; disease detection) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (fraud detection, disease detection), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (fraud detection, disease detection) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (fraud detection, disease detection) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (fraud detection, disease detection) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (fraud detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (fraud detection dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (aplikasi (fraud detection; disease detection)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)") dan subbab berikutnya ("Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (fraud detection, disease detection) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (fraud detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (fraud detection dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (aplikasi (fraud detection; disease detection)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (fraud detection, disease detection) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (fraud detection, disease detection) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai K optimal dipilih lewat validasi silang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (fraud detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)</li>
    <li>Pokok kegagalan model aplikasi (fraud detection pada subbab ini</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (fraud detection, disease detection) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (fraud detection; disease detection)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (fraud detection, disease detection) bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (fraud detection, disease detection) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) diambil kasus yang memuat aplikasi (fraud detection, lalu aplikasi (fraud detection, disease detection) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (fraud detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (fraud detection, disease detection) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (fraud detection, disease detection) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (fraud detection, disease detection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (fraud detection, disease detection) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (fraud detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (fraud detection dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection)</li>
    <li>Pokok disease detection) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (fraud detection, disease detection), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Istilah penyusunnya — aplikasi (fraud detection; disease detection) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (fraud detection, disease detection).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (fraud detection, disease detection), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) yang memuat aplikasi (fraud detection: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (fraud detection, disease detection) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (fraud detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (fraud detection, disease detection), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (fraud detection, disease detection). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (fraud detection, disease detection)" sebagai bekal masuk; tanpa bekal itu, aplikasi (fraud detection, disease detection) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi (fraud detection, disease detection) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang metrics: F1, PR-AUC)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Salah tafsir yang lazim tentang metrics: F1, PR-AUC)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: F1, PR-AUC); Bukti, data, dan contoh pendukung metrics: F1, PR-AUC); Penerapan metrics: F1, PR-AUC) pada kasus nyata; Pertanyaan terbuka terkait metrics: F1, PR-AUC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang metrics: F1, PR-AUC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Pada akhir subbab, pembaca sanggup membedakan metrics: F1 dari PR-AUC) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC)</li>
    <li>Pokok hubungan dasar metrics: F1 pada subbab ini</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: F1, PR-AUC) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang metrics: F1, PR-AUC) dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: F1, PR-AUC), kekeliruan khas pembaca adalah tertukar antara metrics: F1 dan PR-AUC), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: F1 pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)") dan subbab berikutnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metrics: F1, PR-AUC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang metrics: F1, PR-AUC) dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan metrics: F1, PR-AUC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: F1 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: F1 dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang metrics: F1, PR-AUC) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: F1, PR-AUC), kekeliruan khas pembaca adalah tertukar antara metrics: F1 dan PR-AUC), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: F1 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: F1 dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: F1, PR-AUC), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: F1, PR-AUC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: F1, PR-AUC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang metrics: F1, PR-AUC) yang memuat metrics: F1: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada metrics: F1, PR-AUC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: F1 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: F1, PR-AUC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Penerapan metrics: F1, PR-AUC) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metrics: F1, PR-AUC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: F1 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: F1 dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: F1, PR-AUC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang metrics: F1, PR-AUC) dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: F1 dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: F1, PR-AUC) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (metrics: F1; PR-AUC)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang metrics: F1, PR-AUC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: F1, PR-AUC) diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: F1, PR-AUC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: F1 dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada metrics: F1, PR-AUC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: F1 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: F1, PR-AUC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang metrics: F1, PR-AUC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)") dan subbab berikutnya ("Sintesis sementara mengenai metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: F1, PR-AUC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: F1, PR-AUC) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: F1, PR-AUC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: F1, PR-AUC) secara tepat dalam rangkaian salah tafsir yang lazim tentang metrics: F1, PR-AUC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: F1 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: F1 dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC)</li>
    <li>Pokok PR-AUC) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: F1, PR-AUC) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — metrics: F1; PR-AUC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: F1, PR-AUC) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: F1, PR-AUC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang metrics: F1, PR-AUC) diambil kasus yang memuat metrics: F1, lalu metrics: F1, PR-AUC) dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: F1 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: F1, PR-AUC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang metrics: F1, PR-AUC). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metrics: F1, PR-AUC)" sebagai bekal masuk; tanpa bekal itu, metrics: F1, PR-AUC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang metrics: F1, PR-AUC) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang metrics: F1, PR-AUC) dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Class Imbalance: SMOTE dan Class Weight" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Pembelajaran Mesin Klasik. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: class Imbalance: SMOTE dan Class Weight dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
