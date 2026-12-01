<h1>Supervised Learning: Regresi dan Klasifikasi</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Supervised learning (regresi: linear, polynomial, ridge, lasso; klasifikasi: logistic regression, KNN, SVM, naive Bayes, decision tree, random forest); aplikasi (scoring, prediksi). TIDAK membahas deep learning (dibahas di Buku 12-17, rumpun Deep Learning dan Jaringan Saraf)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai K optimal dipilih lewat validasi silang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: supervised Learning: Regresi dan Klasifikasi untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi (scoring, prediksi)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Salah tafsir yang lazim tentang aplikasi (scoring, prediksi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi); Mekanisme aplikasi (scoring, prediksi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (scoring, prediksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (scoring, prediksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (scoring dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (scoring, prediksi) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (scoring, prediksi) dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi)</li>
    <li>Pokok hubungan dasar aplikasi (scoring pada subbab ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (scoring, prediksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (scoring, prediksi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (scoring, prediksi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (scoring, prediksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (scoring, prediksi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (scoring dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (scoring, prediksi) dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (scoring, prediksi), kekeliruan khas pembaca adalah tertukar antara aplikasi (scoring dan prediksi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (scoring pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Mekanisme aplikasi (scoring, prediksi) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (scoring, prediksi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (scoring, prediksi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan aplikasi (scoring, prediksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (scoring dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (scoring, prediksi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (scoring, prediksi) dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (scoring, prediksi), kekeliruan khas pembaca adalah tertukar antara aplikasi (scoring dan prediksi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (scoring dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (scoring, prediksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (scoring, prediksi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi (scoring, prediksi) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (scoring, prediksi) dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso; Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso; Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian supervised learning (regresi: linear dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok hubungan dasar supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada supervised learning (regresi: linear, polynomial, ridge, lasso ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung supervised learning (regresi: linear pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan supervised learning (regresi: linear dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok kegagalan model supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai supervised learning (regresi: linear dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso; Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata; Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso; Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung supervised learning (regresi: linear pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab berikutnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan supervised learning (regresi: linear dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem residual adalah selisih prediksi dan nilai sebenarnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait supervised learning (regresi: linear dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai supervised learning (regresi: linear dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini; Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata; Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso; Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian supervised learning (regresi: linear dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab berikutnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan supervised learning (regresi: linear dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai supervised learning (regresi: linear dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang supervised learning (regresi: linear dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan supervised learning (regresi: linear dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai supervised learning (regresi: linear dalam mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Klasifikasi: logistic regression, KNN, SVM, naive Bayes". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Klasifikasi: logistic regression, KNN, SVM, naive Bayes</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes; Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes; Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil klasifikasi: logistic regression dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian klasifikasi: logistic regression dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, klasifikasi: logistic regression, KNN, SVM, naive Bayes meletakkan bekal bagi seluruh rangkaian klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung klasifikasi: logistic regression pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini klasifikasi: logistic regression, KNN, SVM, naive Bayes dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian klasifikasi: logistic regression, KNN, SVM, naive Bayes. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok klasifikasi: logistic regression tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok kegagalan model klasifikasi: logistic regression pada subbab ini</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini klasifikasi: logistic regression, KNN, SVM, naive Bayes dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai klasifikasi: logistic regression dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah klasifikasi: logistic regression, KNN, SVM, naive Bayes, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes yang memuat klasifikasi: logistic regression: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada klasifikasi: logistic regression diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada klasifikasi: logistic regression, KNN, SVM, naive Bayes ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian klasifikasi: logistic regression, KNN, SVM, naive Bayes. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai klasifikasi: logistic regression — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal klasifikasi: logistic regression, KNN, SVM, naive Bayes untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi (scoring, prediksi)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teknik analisis terkait aplikasi (scoring, prediksi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi); Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi); Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi (scoring, prediksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (scoring, prediksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (scoring dalam teknik analisis terkait aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (scoring, prediksi). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (scoring, prediksi) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi (scoring, prediksi). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (scoring, prediksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi (scoring, prediksi)</li>
    <li>Pokok kegagalan model aplikasi (scoring pada subbab ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (scoring, prediksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (scoring dalam teknik analisis terkait aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (scoring, prediksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (scoring, prediksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai K optimal dipilih lewat validasi silang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (scoring dalam teknik analisis terkait aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (scoring, prediksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (scoring dalam teknik analisis terkait aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (scoring, prediksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (scoring, prediksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (scoring dalam teknik analisis terkait aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi (scoring, prediksi) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (scoring, prediksi) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso; Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata; Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso; Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung supervised learning (regresi: linear pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan supervised learning (regresi: linear dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok kegagalan model supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait supervised learning (regresi: linear dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan supervised learning (regresi: linear dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai supervised learning (regresi: linear dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini; Mekanisme aplikasi (scoring, prediksi) langkah demi langkah; Penerapan aplikasi (scoring, prediksi) pada kasus nyata; Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (scoring dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme aplikasi (scoring, prediksi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (scoring, prediksi) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (scoring, prediksi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (scoring, prediksi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (scoring dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini</li>
    <li>Pokok prediksi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (scoring, prediksi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (scoring, prediksi), kekeliruan khas pembaca adalah tertukar antara aplikasi (scoring dan prediksi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (scoring, prediksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (scoring dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini</li>
    <li>Pokok prediksi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (scoring, prediksi) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (scoring, prediksi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (scoring, prediksi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (scoring dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (scoring, prediksi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (scoring, prediksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (scoring dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi (scoring, prediksi) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso; Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah; Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian supervised learning (regresi: linear dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok hubungan dasar supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada supervised learning (regresi: linear, polynomial, ridge, lasso ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (XGBoost dan LightGBM unggul di kompetisi data); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme supervised learning (regresi: linear dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai supervised learning (regresi: linear dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada supervised learning (regresi: linear, polynomial, ridge, lasso ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini; Mekanisme klasifikasi: logistic regression, KNN, SVM, naive Bayes langkah demi langkah; Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes; Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian klasifikasi: logistic regression dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme klasifikasi: logistic regression, KNN, SVM, naive Bayes langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, klasifikasi: logistic regression, KNN, SVM, naive Bayes meletakkan bekal bagi seluruh rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ke depan, hasilnya diteruskan ke "Mekanisme klasifikasi: logistic regression, KNN, SVM, naive Bayes langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme klasifikasi: logistic regression, KNN, SVM, naive Bayes langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai klasifikasi: logistic regression — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme klasifikasi: logistic regression dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah klasifikasi: logistic regression, KNN, SVM, naive Bayes, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (klasifikasi: logistic regression; naive Bayes) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes yang memuat klasifikasi: logistic regression: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada klasifikasi: logistic regression diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada klasifikasi: logistic regression, KNN, SVM, naive Bayes ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung klasifikasi: logistic regression pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Mekanisme klasifikasi: logistic regression, KNN, SVM, naive Bayes langkah demi langkah") dan subbab berikutnya ("Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme klasifikasi: logistic regression, KNN, SVM, naive Bayes langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan klasifikasi: logistic regression dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada kasus nyata pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Sejarah singkat pemahaman tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, kekeliruan khas pembaca adalah tertukar antara klasifikasi: logistic regression dan naive Bayes, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai klasifikasi: logistic regression — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang klasifikasi: logistic regression dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah klasifikasi: logistic regression, KNN, SVM, naive Bayes, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes yang memuat klasifikasi: logistic regression: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada klasifikasi: logistic regression diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok klasifikasi: logistic regression tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan klasifikasi: logistic regression dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, kekeliruan khas pembaca adalah tertukar antara klasifikasi: logistic regression dan naive Bayes, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah klasifikasi: logistic regression, KNN, SVM, naive Bayes, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes yang memuat klasifikasi: logistic regression: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada klasifikasi: logistic regression diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk klasifikasi: logistic regression, KNN, SVM, naive Bayes untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso; Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah; Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian supervised learning (regresi: linear dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok hubungan dasar supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme supervised learning (regresi: linear dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada supervised learning (regresi: linear, polynomial, ridge, lasso ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung supervised learning (regresi: linear pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang supervised learning (regresi: linear dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan supervised learning (regresi: linear dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai K optimal dipilih lewat validasi silang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai supervised learning (regresi: linear dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso; Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso; Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso; Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok hubungan dasar supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung supervised learning (regresi: linear pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok kegagalan model supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai supervised learning (regresi: linear dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait supervised learning (regresi: linear dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang supervised learning (regresi: linear dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso; Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso; Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso; Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok kegagalan model supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai supervised learning (regresi: linear dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada supervised learning (regresi: linear, polynomial, ridge, lasso ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (XGBoost dan LightGBM unggul di kompetisi data); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait supervised learning (regresi: linear dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan supervised learning (regresi: linear dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar klasifikasi: logistic regression, KNN, SVM, naive Bayes; Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata; Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes; Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai klasifikasi: logistic regression — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok hubungan dasar klasifikasi: logistic regression pada subbab ini</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab berikutnya ("Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, klasifikasi: logistic regression, KNN, SVM, naive Bayes meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ke depan, hasilnya diteruskan ke "Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada klasifikasi: logistic regression, KNN, SVM, naive Bayes rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai K optimal dipilih lewat validasi silang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai klasifikasi: logistic regression — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan klasifikasi: logistic regression dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada kasus nyata pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (klasifikasi: logistic regression; naive Bayes) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada klasifikasi: logistic regression, KNN, SVM, naive Bayes rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok kegagalan model klasifikasi: logistic regression pada subbab ini</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (klasifikasi: logistic regression; naive Bayes) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan klasifikasi: logistic regression, KNN, SVM, naive Bayes pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok klasifikasi: logistic regression tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai klasifikasi: logistic regression dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah klasifikasi: logistic regression, KNN, SVM, naive Bayes, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (klasifikasi: logistic regression; naive Bayes) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes yang memuat klasifikasi: logistic regression: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada klasifikasi: logistic regression diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada klasifikasi: logistic regression, KNN, SVM, naive Bayes ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SVM efektif pada ruang berdimensi tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil klasifikasi: logistic regression dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait klasifikasi: logistic regression dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (klasifikasi: logistic regression; naive Bayes) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pada akhir subbab, pembaca sanggup membedakan klasifikasi: logistic regression dari naive Bayes dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan klasifikasi: logistic regression dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi (scoring, prediksi)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada klasifikasi: logistic regression, KNN, SVM, naive Bayes rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada klasifikasi: logistic regression, KNN, SVM, naive Bayes. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Bukti dan data mengenai aplikasi (scoring, prediksi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme aplikasi (scoring, prediksi) langkah demi langkah; Penerapan aplikasi (scoring, prediksi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi); Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (scoring, prediksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (scoring, prediksi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (scoring dalam bukti dan data mengenai aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (scoring, prediksi). Ruang subbab berikutnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (scoring, prediksi) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi (scoring, prediksi). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (scoring, prediksi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (scoring, prediksi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi (scoring, prediksi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (scoring, prediksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (scoring, prediksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (scoring dalam bukti dan data mengenai aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (scoring, prediksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (scoring, prediksi) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (scoring, prediksi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (scoring, prediksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi (scoring, prediksi)</li>
    <li>Pokok kegagalan model aplikasi (scoring pada subbab ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (scoring, prediksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (scoring, prediksi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (scoring dalam bukti dan data mengenai aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (scoring dalam bukti dan data mengenai aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (scoring, prediksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (scoring, prediksi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi (scoring, prediksi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (scoring dalam bukti dan data mengenai aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi (scoring, prediksi) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (scoring, prediksi) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini; Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah; Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso; Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian supervised learning (regresi: linear dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab berikutnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme supervised learning (regresi: linear dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian supervised learning (regresi: linear, polynomial, ridge, lasso dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung supervised learning (regresi: linear pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") dan subbab berikutnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Pada akhir subbab, pembaca sanggup membedakan supervised learning (regresi: linear dari polynomial dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan supervised learning (regresi: linear dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada supervised learning (regresi: linear, polynomial, ridge, lasso ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (XGBoost dan LightGBM unggul di kompetisi data); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil supervised learning (regresi: linear dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok kegagalan model supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan supervised learning (regresi: linear, polynomial, ridge, lasso pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang supervised learning (regresi: linear dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso; Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah; Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso; Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok hubungan dasar supervised learning (regresi: linear pada subbab ini</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, supervised learning (regresi: linear, polynomial, ridge, lasso meletakkan bekal bagi seluruh rangkaian pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Ke depan, hasilnya diteruskan ke "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai K optimal dipilih lewat validasi silang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme supervised learning (regresi: linear dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada supervised learning (regresi: linear, polynomial, ridge, lasso, kekeliruan khas pembaca adalah tertukar antara supervised learning (regresi: linear dan polynomial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok supervised learning (regresi: linear tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung supervised learning (regresi: linear pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: supervised learning (regresi: linear, polynomial, ridge, lasso dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — supervised learning (regresi: linear; polynomial; ridge — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada supervised learning (regresi: linear, polynomial, ridge, lasso bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal supervised learning (regresi: linear, polynomial, ridge, lasso dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso diambil kasus yang memuat supervised learning (regresi: linear, lalu supervised learning (regresi: linear, polynomial, ridge, lasso dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data supervised learning (regresi: linear dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga supervised learning (regresi: linear, polynomial, ridge, lasso harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Ruang subbab sebelumnya ("Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme supervised learning (regresi: linear, polynomial, ridge, lasso langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan supervised learning (regresi: linear dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti supervised learning (regresi: linear, polynomial, ridge, lasso sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (supervised learning (regresi: linear; polynomial; ridge) diurai lebih dulu, sebab kekeliruan pada pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur supervised learning (regresi: linear, polynomial, ridge, lasso diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi supervised learning (regresi: linear, polynomial, ridge, lasso pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus supervised learning (regresi: linear dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada supervised learning (regresi: linear, polynomial, ridge, lasso, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data supervised learning (regresi: linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang supervised learning (regresi: linear, polynomial, ridge, lasso dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil supervised learning (regresi: linear, polynomial, ridge, lasso sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada supervised learning (regresi: linear, polynomial, ridge, lasso rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear, polynomial, ridge, lasso</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan supervised learning (regresi: linear, polynomial, ridge, lasso secara tepat dalam rangkaian pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai supervised learning (regresi: linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam supervised learning (regresi: linear dalam pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso</li>
    <li>Pokok polynomial pada subbab ini</li>
    <li>Pokok ridge pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah supervised learning (regresi: linear, polynomial, ridge, lasso, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — supervised learning (regresi: linear; polynomial; ridge — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks supervised learning (regresi: linear, polynomial, ridge, lasso.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso yang memuat supervised learning (regresi: linear: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada supervised learning (regresi: linear, polynomial, ridge, lasso baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada supervised learning (regresi: linear diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada supervised learning (regresi: linear, polynomial, ridge, lasso, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan supervised learning (regresi: linear, polynomial, ridge, lasso" sebagai bekal masuk; tanpa bekal itu, supervised learning (regresi: linear, polynomial, ridge, lasso kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: supervised learning (regresi: linear, polynomial, ridge, lasso untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (scoring, prediksi)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pendalaman: aplikasi (scoring, prediksi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi); Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi); Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (scoring, prediksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian pendalaman: aplikasi (scoring, prediksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (scoring dalam pendalaman: aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (scoring, prediksi). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (scoring, prediksi) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (scoring, prediksi). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian pendalaman: aplikasi (scoring, prediksi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (scoring — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: aplikasi (scoring, prediksi)</li>
    <li>Pokok hubungan dasar aplikasi (scoring pada subbab ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (scoring, prediksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (scoring, prediksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (scoring, prediksi) dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (scoring, prediksi), kekeliruan khas pembaca adalah tertukar antara aplikasi (scoring dan prediksi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian pendalaman: aplikasi (scoring, prediksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: aplikasi (scoring, prediksi)</li>
    <li>Pokok kegagalan model aplikasi (scoring pada subbab ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (scoring, prediksi) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian pendalaman: aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (scoring dalam pendalaman: aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (scoring, prediksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (scoring, prediksi) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (scoring, prediksi), kekeliruan khas pembaca adalah tertukar antara aplikasi (scoring dan prediksi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian pendalaman: aplikasi (scoring, prediksi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (scoring — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (scoring dalam pendalaman: aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (scoring, prediksi) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi); Penerapan aplikasi (scoring, prediksi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (scoring dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (scoring, prediksi) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</li>
    <li>Pokok hubungan dasar aplikasi (scoring pada subbab ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (scoring, prediksi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (scoring, prediksi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (scoring, prediksi), kekeliruan khas pembaca adalah tertukar antara aplikasi (scoring dan prediksi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (scoring, prediksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (scoring tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (scoring dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (scoring; prediksi)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (scoring, prediksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (scoring dari prediksi) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</li>
    <li>Pokok kegagalan model aplikasi (scoring pada subbab ini</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (scoring, prediksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (scoring, prediksi) diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (scoring, prediksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (scoring dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (scoring, prediksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (scoring yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (scoring, prediksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Penerapan aplikasi (scoring, prediksi) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (scoring, prediksi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (scoring, prediksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (scoring — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (scoring dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (scoring, prediksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (scoring dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (scoring, prediksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (scoring; prediksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (scoring, prediksi) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (scoring, prediksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) diambil kasus yang memuat aplikasi (scoring, lalu aplikasi (scoring, prediksi) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (scoring dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (scoring, prediksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (scoring, prediksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (scoring, prediksi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (scoring dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (scoring dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi)</li>
    <li>Pokok prediksi) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (scoring, prediksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (scoring; prediksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (scoring, prediksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (scoring, prediksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) yang memuat aplikasi (scoring: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (scoring, prediksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (scoring diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (scoring, prediksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (scoring, prediksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (scoring, prediksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (scoring, prediksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi (scoring, prediksi) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes; Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes; Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil klasifikasi: logistic regression dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian klasifikasi: logistic regression dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, klasifikasi: logistic regression, KNN, SVM, naive Bayes meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil klasifikasi: logistic regression dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok kegagalan model klasifikasi: logistic regression pada subbab ini</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian klasifikasi: logistic regression, KNN, SVM, naive Bayes dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok klasifikasi: logistic regression tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai klasifikasi: logistic regression dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada klasifikasi: logistic regression, KNN, SVM, naive Bayes rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai klasifikasi: logistic regression — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait klasifikasi: logistic regression dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: klasifikasi: logistic regression, KNN, SVM, naive Bayes dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — klasifikasi: logistic regression; naive Bayes — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada klasifikasi: logistic regression, KNN, SVM, naive Bayes bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes diambil kasus yang memuat klasifikasi: logistic regression, lalu klasifikasi: logistic regression, KNN, SVM, naive Bayes dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data klasifikasi: logistic regression dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga klasifikasi: logistic regression, KNN, SVM, naive Bayes harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil klasifikasi: logistic regression dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan klasifikasi: logistic regression dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (klasifikasi: logistic regression; naive Bayes) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur klasifikasi: logistic regression, KNN, SVM, naive Bayes diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi klasifikasi: logistic regression, KNN, SVM, naive Bayes pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus klasifikasi: logistic regression dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data klasifikasi: logistic regression yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang klasifikasi: logistic regression, KNN, SVM, naive Bayes dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil klasifikasi: logistic regression, KNN, SVM, naive Bayes sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada klasifikasi: logistic regression, KNN, SVM, naive Bayes rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem residual adalah selisih prediksi dan nilai sebenarnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression, KNN, SVM, naive Bayes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan klasifikasi: logistic regression, KNN, SVM, naive Bayes secara tepat dalam rangkaian pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil klasifikasi: logistic regression dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam klasifikasi: logistic regression dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes</li>
    <li>Pokok naive Bayes pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah klasifikasi: logistic regression, KNN, SVM, naive Bayes, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — klasifikasi: logistic regression; naive Bayes — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks klasifikasi: logistic regression, KNN, SVM, naive Bayes.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes yang memuat klasifikasi: logistic regression: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada klasifikasi: logistic regression diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada klasifikasi: logistic regression, KNN, SVM, naive Bayes, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan klasifikasi: logistic regression, KNN, SVM, naive Bayes" sebagai bekal masuk; tanpa bekal itu, klasifikasi: logistic regression, KNN, SVM, naive Bayes kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar klasifikasi: logistic regression, KNN, SVM, naive Bayes untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Supervised Learning: Regresi dan Klasifikasi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Ruang subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: supervised Learning: Regresi dan Klasifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Pembelajaran Mesin Klasik. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
